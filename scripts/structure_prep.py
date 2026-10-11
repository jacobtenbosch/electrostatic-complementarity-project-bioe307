"""Structure preparation: PDB file + chain lists -> atoms of component 1 / component 2.

Rules (see README / the Phase 2 plan):
  * waters (HOH/DOD), hydrogens and occupancy-0.00 atoms are removed;
  * alternate conformations: per residue keep the altloc label with the highest
    total occupancy (ties -> first in file);
  * ATOM records on listed chains form the components; unlisted polymer chains are dropped;
  * modified residues (HETATM inside a listed chain, identified by MODRES or by
    peptide bonds) are protein of that chain;
  * every other HETATM is a ligand, assigned by chain ID (rule 1), dropped if on an
    unlisted polymer chain (rule 2), or attached via LINK / contacts when its chain ID
    carries no polymer atoms (rule 3).
"""
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from radii import RadiusTable, STANDARD_RESIDUES

WATER = {"HOH", "DOD"}
PEPTIDE_BOND_A = 2.0     # C(i)-N(i+1) distance accepted as a peptide bond
CONTACT_CUTOFF_A = 4.5   # heavy-atom pair distance for ligand-to-chain contacts (rule 3)


class AmbiguousLigand(Exception):
    """A rule-3 ligand cluster ties between targets; the user must decide."""


@dataclass
class Atom:
    record: str
    name: str
    altloc: str
    resname: str
    chain: str
    resid: str            # residue number + insertion code, stripped
    x: float
    y: float
    z: float
    occ: float
    element: str
    # set during preparation
    component: int = 0
    polymer: bool = False
    parent: str = None
    n_terminal: bool = False
    radius: float = 0.0
    radius_source: str = ""
    radius_reason: str = None
    area_alone: float = 0.0
    area_complex: float = 0.0

    @property
    def res_key(self):
        return (self.chain, self.resid, self.resname)

    @property
    def coord(self):
        return (self.x, self.y, self.z)


@dataclass
class Prepared:
    code: str
    atoms: list = field(default_factory=list)      # component 1 atoms, then component 2
    n1: int = 0
    n2: int = 0
    ligand_rows: list = field(default_factory=list)
    modres_rows: list = field(default_factory=list)
    fallback_rows: list = field(default_factory=list)
    warnings: list = field(default_factory=list)
    ligand_groups: list = field(default_factory=list)   # (row, [Atom]) for area reporting


def _element(line):
    el = line[76:78].strip().upper()
    if el:
        return el
    name = line[12:16].strip().lstrip("0123456789")
    return name[:1].upper()


def parse_pdb(path: Path):
    atoms, links, modres = [], [], {}
    with Path(path).open() as f:
        for line in f:
            rec = line[:6].strip()
            if rec == "ENDMDL":
                break
            if rec in ("ATOM", "HETATM"):
                atoms.append(Atom(
                    record=rec, name=line[12:16].strip(), altloc=line[16],
                    resname=line[17:20].strip(), chain=line[21],
                    resid=line[22:27].strip(),
                    x=float(line[30:38]), y=float(line[38:46]), z=float(line[46:54]),
                    occ=float(line[54:60]) if line[54:60].strip() else 1.0,
                    element=_element(line)))
            elif rec == "LINK":
                a = (line[21], line[22:27].strip())
                b = (line[51], line[52:57].strip())
                links.append((a, b))
            elif rec == "MODRES":
                modres[(line[16], (line[18:22] + line[22]).strip())] = (
                    line[12:15].strip(), line[24:27].strip())
    return atoms, links, modres


def _has_peptide_bond(res_atoms, chain_atoms, res_key):
    names = {a.name: a for a in res_atoms}
    if not all(n in names for n in ("N", "CA", "C")):
        return False
    c, n = names["C"], names["N"]
    for o in chain_atoms:
        if (o.chain, o.resid) == (res_key[0], res_key[1]):
            continue
        if o.name == "N" and np.linalg.norm(np.subtract(c.coord, o.coord)) <= PEPTIDE_BOND_A:
            return True
        if o.name == "C" and np.linalg.norm(np.subtract(n.coord, o.coord)) <= PEPTIDE_BOND_A:
            return True
    return False


def prepare(code, pdb_path, comp1_chains, comp2_chains, radii: RadiusTable):
    out = Prepared(code=code)
    comp_of = {ch: 1 for ch in comp1_chains}
    comp_of.update({ch: 2 for ch in comp2_chains})
    if set(comp1_chains) & set(comp2_chains):
        raise ValueError("a chain appears in both components")

    raw, links, modres = parse_pdb(pdb_path)
    polymer_chains = {a.chain for a in raw if a.record == "ATOM"}
    missing = [ch for ch in comp_of if ch not in polymer_chains]
    if missing:
        raise ValueError(f"listed chain(s) with no ATOM records in file: {','.join(missing)}")

    # 1-3: waters, hydrogens, zero occupancy, altlocs
    n_water = sum(a.resname in WATER for a in raw)
    atoms = [a for a in raw if a.resname not in WATER]
    n_h = sum(a.element in ("H", "D") for a in atoms)
    atoms = [a for a in atoms if a.element not in ("H", "D")]
    n_zero = sum(a.occ == 0.0 for a in atoms)
    atoms = [a for a in atoms if a.occ != 0.0]

    by_res = defaultdict(list)
    for a in atoms:
        by_res[a.res_key].append(a)
    n_alt = 0
    chosen = {}
    for key, ras in by_res.items():
        labels = [a.altloc for a in ras if a.altloc != " "]
        if not labels:
            continue
        occ = defaultdict(float)
        order = []
        for a in ras:
            if a.altloc != " ":
                if a.altloc not in occ:
                    order.append(a.altloc)
                occ[a.altloc] += a.occ
        best = max(order, key=lambda l: (occ[l], -order.index(l)))
        chosen[key] = best
        n_alt += 1
    atoms = [a for a in atoms
             if a.altloc == " " or chosen.get(a.res_key) == a.altloc]

    # terminal residue per chain: first ATOM residue in file order
    first_res = {}
    for a in raw:
        if a.record == "ATOM" and a.chain not in first_res:
            first_res[a.chain] = (a.chain, a.resid)

    chain_atoms = defaultdict(list)
    for a in atoms:
        chain_atoms[a.chain].append(a)

    kept = []
    # ATOM records
    for a in atoms:
        if a.record == "ATOM" and a.chain in comp_of:
            a.component, a.polymer = comp_of[a.chain], True
            a.parent = a.resname if a.resname in STANDARD_RESIDUES else None
            kept.append(a)

    # HETATM residues
    het = defaultdict(list)
    for a in atoms:
        if a.record == "HETATM":
            het[a.res_key].append(a)

    ligand_residues = {}   # key -> atoms (after modified-residue split)
    for key, ras in het.items():
        chain, resid, resname = key
        if chain not in comp_of:
            ligand_residues[key] = ras
            continue
        how, parent = None, None
        if (chain, resid) in modres:
            how = "MODRES"
            parent = modres[(chain, resid)][1]
        elif _has_peptide_bond(ras, chain_atoms[chain], key):
            how = "peptide-bond"
            parent = resname if resname in STANDARD_RESIDUES else None
        if how is None:
            ligand_residues[key] = ras
            continue
        if parent not in STANDARD_RESIDUES:
            parent = None
        for a in ras:
            a.component, a.polymer, a.parent = comp_of[chain], True, parent
            kept.append(a)
        out.modres_rows.append({
            "pdb_code": code, "residue": resname, "chain": chain, "resid": resid,
            "identified_by": how, "parent": parent or "",
            "outcome": f"polymer residue of component {comp_of[chain]}"})

    # ligands
    polymer_atoms = [a for a in atoms if a.record == "ATOM"]
    poly_xyz = np.array([a.coord for a in polymer_atoms]) if polymer_atoms else np.zeros((0, 3))
    poly_chain = np.array([a.chain for a in polymer_atoms])

    only_chain_res = defaultdict(list)   # ligand-only chain -> residue keys
    for key, ras in ligand_residues.items():
        chain = key[0]
        if chain in comp_of:                                   # rule 1
            for a in ras:
                a.component = comp_of[chain]
                kept.append(a)
            _log_ligand(out, code, key, "1: chain listed", f"component {comp_of[chain]}", {}, ras)
        elif chain in polymer_chains:                           # rule 2
            _log_ligand(out, code, key, "2: unlisted polymer chain", "dropped", {}, ras)
        else:
            only_chain_res[chain].append(key)

    for chain, surviving in only_chain_res.items():             # rule 3
        # connectivity is taken from every HETATM residue of the chain in the file, so a
        # residue removed by the occupancy filter (e.g. the NAG bonded to the Asn) still
        # carries its LINK to the polymer.
        keys = sorted({a.res_key for a in raw
                       if a.record == "HETATM" and a.chain == chain and a.resname not in WATER})
        parent_of = {k: k for k in keys}

        def find(k):
            while parent_of[k] != k:
                parent_of[k] = parent_of[parent_of[k]]
                k = parent_of[k]
            return k
        resid_to_key = {(k[0], k[1]): k for k in keys}
        for a, b in links:
            if a in resid_to_key and b in resid_to_key:
                parent_of[find(resid_to_key[a])] = find(resid_to_key[b])
        clusters = defaultdict(list)
        for k in keys:
            clusters[find(k)].append(k)
        for ckeys in clusters.values():
            res_ids = {(k[0], k[1]) for k in ckeys}
            latoms = [a for k in ckeys for a in ligand_residues.get(k, [])]
            if not latoms:
                continue
            ckeys = [k for k in ckeys if k in ligand_residues]
            linked = Counter()
            for a, b in links:
                for x, y in ((a, b), (b, a)):
                    if x in res_ids and y[0] != chain and y[0] in polymer_chains:
                        linked[y[0]] += 1
            contacts = Counter()
            if len(poly_xyz):
                lx = np.array([a.coord for a in latoms])
                d = np.linalg.norm(lx[:, None, :] - poly_xyz[None, :, :], axis=2)
                hit = (d < CONTACT_CUTOFF_A).sum(axis=0)
                for ch in set(poly_chain):
                    n = int(hit[poly_chain == ch].sum())
                    if n:
                        contacts[str(ch)] = n
            comp, rule, flag = _decide_cluster(chain, linked, contacts, comp_of)
            names = "+".join(sorted({k[2] for k in ckeys}))
            if comp:
                for a in latoms:
                    a.component = comp
                    kept.append(a)
            _log_ligand(out, code, (chain, ",".join(sorted(k[1] for k in ckeys)), names),
                        rule, f"component {comp}" if comp else "dropped",
                        {"LINK": dict(linked), "contacts": dict(contacts)}, latoms, flag)

    # radii + ordering
    for a in kept:
        n_term = False
        if a.polymer and a.resname in STANDARD_RESIDUES and a.name == "N" \
                and first_res.get(a.chain) == (a.chain, a.resid):
            n_term = not any(
                o.name == "C" and (o.chain, o.resid) != (a.chain, a.resid)
                and np.linalg.norm(np.subtract(a.coord, o.coord)) <= PEPTIDE_BOND_A
                for o in chain_atoms[a.chain])
        a.n_terminal = n_term
        a.radius, a.radius_source, a.radius_reason = radii.lookup(
            a.parent, a.name, a.element, a.polymer, n_term, a.resname)
        if a.radius_source in ("fallback", "override"):
            out.fallback_rows.append({
                "pdb_code": code, "chain": a.chain, "residue": a.resname, "resid": a.resid,
                "atom": a.name, "element": a.element, "radius_A": a.radius,
                "reason": a.radius_reason})

    c1 = [a for a in kept if a.component == 1]
    c2 = [a for a in kept if a.component == 2]
    if not c1 or not c2:
        raise ValueError(f"empty component (c1={len(c1)}, c2={len(c2)})")
    out.atoms = c1 + c2
    out.n1, out.n2 = len(c1), len(c2)

    # tie ligand rows to the kept atoms for area reporting
    for row, latoms in out.ligand_groups:
        row["_atoms"] = [a for a in latoms if a.component]

    w = out.warnings
    if n_h:
        w.append(f"{n_h} H removed")
    if n_zero:
        w.append(f"{n_zero} zero-occupancy atoms dropped")
    if n_alt:
        w.append(f"{n_alt} residue(s) with altlocs resolved")
    if n_water:
        w.append(f"{n_water} water atoms removed")
    unlisted = sorted(polymer_chains - set(comp_of))
    if unlisted:
        w.append(f"unlisted chains excluded: {','.join(unlisted)}")
    if out.modres_rows:
        w.append(f"{len(out.modres_rows)} modified residue(s) treated as protein")
    kept_lig = [r for r in out.ligand_rows if r["assignment"] != "dropped"]
    drop_lig = [r for r in out.ligand_rows if r["assignment"] == "dropped"]
    if kept_lig:
        w.append("ligands kept: " + ",".join(sorted({r["residue"] for r in kept_lig})))
    if drop_lig:
        w.append("ligands dropped: " + ",".join(sorted({r["residue"] for r in drop_lig})))
    flagged = [r for r in out.ligand_rows if r.get("flag")]
    if flagged:
        w.append("ligand flag: " + "; ".join(sorted({r["flag"] for r in flagged})))
    nterm = sum(a.n_terminal for a in out.atoms)
    if nterm:
        w.append(f"{nterm} N-terminal N set tetrahedral")
    return out


def _log_ligand(out, code, key, rule, assignment, evidence, latoms, flag=""):
    row = {"pdb_code": code, "chain": key[0], "resid": key[1], "residue": key[2],
           "rule": rule, "assignment": assignment, "n_atoms": len(latoms),
           "LINK": evidence.get("LINK", ""), "contacts": evidence.get("contacts", ""),
           "flag": flag}
    out.ligand_rows.append(row)
    out.ligand_groups.append((row, latoms))


def _decide_cluster(chain, linked, contacts, comp_of):
    """Rule 3. Returns (component or None, rule text, flag text)."""
    both = {comp_of[c] for c in contacts if c in comp_of}
    flag = "contacts both components" if len(both) == 2 else ""
    if linked:
        comps = {comp_of[c] for c in linked if c in comp_of}
        if len(comps) == 1:
            return comps.pop(), "3: LINK", flag
        if not comps:
            return None, "3: LINK to unlisted chain", flag
        sums = {c: sum(n for ch, n in contacts.items() if comp_of.get(ch) == c) for c in comps}
        if len(set(sums.values())) == 1:
            raise AmbiguousLigand(f"ligand chain {chain}: LINK to both components, equal contacts")
        return max(sums, key=sums.get), "3: LINK to both, larger contacts", "linked to both components"
    if not contacts:
        return None, "3: no contact", flag
    top = max(contacts.values())
    tops = [c for c, n in contacts.items() if n == top]
    targets = {comp_of.get(c, 0) for c in tops}
    if len(targets) > 1:
        raise AmbiguousLigand(f"ligand chain {chain}: tied contacts to chains {tops}")
    t = targets.pop()
    return (t or None), "3: contacts", flag
