# Electrostatic Complementarity — BIOE 307 Final Project

Replicating the analyses from:

> Lo Conte, L., Chothia, C. & Janin, J. (1999). The Atomic Structure of
> Protein-Protein Recognition Sites. *J. Mol. Biol.* 285, 2177-2198.

The paper characterizes 75 protein-protein complex interfaces from the PDB:
interface area (ASA), atom classification (contact/buried/peripheral),
chemical and amino-acid composition, hydrogen bonding, interface waters, and
Voronoi-based atomic packing density. This project reproduces each of those
calculations with modern open-source tools (FreeSASA, PyMOL, custom Python)
rather than just summarizing the paper's findings.

## Status

- [x] **Phase 1 — Dataset construction**: fetch the 72 publicly-deposited
      structures from Table 1 (3 of the paper's 75 complexes were gift
      coordinates never deposited to the PDB and are excluded).
- [x] **Phase 2 — Interface area (ASA) via FreeSASA**: B for each complex, Figure 1 equivalent
- [x] **Phase 3 — Atom classification (A/B/C) and Table 3**: interface atoms split into peripheral / contact / buried (Voronoi packing density is a separate later phase)
- [ ] Phase 4 — Chemical/amino-acid composition of interfaces
- [x] **Phase 5a — Interface hydrogen bonds (HBPLUS)**: Nhb per complex, Tables 5A/5B
- [ ] Phase 5b — Interface water molecules
- [ ] Packing density (Voronoi) — own later phase

## Repository structure

```
ppi-interfaces/
├── data/
│   ├── pdb_codes.csv       # the 72 PDB codes from Table 1, with description/category
│   ├── raw_pdb/            # downloaded structures (one .pdb per code)
│   ├── chain_assignments.csv # reviewed, hand-edited chain -> component split (input to Phase 2)
│   ├── radii/              # paper radius classes, residue/atom -> class lookup, element fallback
│   ├── components/         # (future) per-component split structures for ASA comparisons
│   └── reference/          # paper values (Table 1 Nhb, class means, Table 5), comparison only
├── logs/
│   ├── fetch_log.csv       # outcome of each download attempt
│   ├── radius_fallback_log.csv, ligand_assignment_log.csv, modified_residue_log.csv  # Phase 2
├── results/
│   ├── interface_areas.csv # B per complex (Phase 2)
│   ├── ligand_rule_change_report.md
│   └── nslices_sensitivity.csv
├── figures/
│   ├── fig1_interface_area_histogram.png
│   └── fig2_atom_class_fractions.png
├── scripts/
│   ├── fetch_structures.py # downloads all codes in data/pdb_codes.csv from RCSB
│   ├── assign_chains.py    # drafts data/chain_assignments.csv from COMPND headers (run on request only)
│   ├── compute_interface_areas.py  # Phase 2 entry point (uses radii.py, structure_prep.py, sasa.py)
│   ├── plot_interface_areas.py     # Figure 1 equivalent from results/interface_areas.csv
│   ├── classify_atoms.py   # Phase 3 entry point (A/B/C classes, Table 3)
│   ├── plot_atom_classes.py # Figure 2 equivalent (A/B/C fractions per group)
│   ├── test_atom_classification.py
│   ├── test_ligand_assignment.py
│   ├── ligand_rule_report.py # before/after report for the ligand rule change
│   ├── hbond_interface.py  # Phase 5a entry point (classification, Tables 5A/5B)
│   ├── hbplus_io.py        # HBPLUS subprocess wrapper + .hb2 parser
│   └── test_hbond_classification.py
├── fetch-structures        # wrapper: runs fetch_structures.py via the venv, no activation needed
├── compute-interface-areas # wrapper: runs compute_interface_areas.py via the venv
├── classify-atoms          # wrapper: runs classify_atoms.py via the venv
├── hbond-interfaces        # wrapper: runs hbond_interface.py via the venv
└── requirements.txt
```

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
# Download all structures listed in data/pdb_codes.csv into data/raw_pdb/
./fetch-structures

# Draft the chain -> component assignment (one-off; see below)
python scripts/assign_chains.py

# Phase 2: interface areas, logs, figure (add --sensitivity for the n-slices check,
# --only 1tco 2ptc to run a subset)
./compute-interface-areas
```

`./fetch-structures` is a wrapper that calls the venv's Python directly —
it works from a plain terminal with no `source venv/bin/activate` step and no
typing `python`. (It only exists for `fetch_structures.py`, the script run
most often with different inputs; `assign_chains.py` still goes through the
venv the normal way.)

`fetch_structures.py` is idempotent and skips files that already exist; pass
`--force` to re-download everything.

### Chain assignments

Interface area needs each complex split into its two components.
`scripts/assign_chains.py` drafts that split from each file's COMPND records
and the `description` column of `data/pdb_codes.csv`, flagging anything it
cannot resolve (multi-chain components, uneven stoichiometry, unmatched names).
When a structure holds several copies of the complex it keeps the best-ordered
one (lowest mean B-factor) and lists the rest in `chains_not_selected`.

`data/chain_assignments.csv` is the reviewed result and is meant to be edited by
hand; later phases treat it as a fixed input. The script is a run-on-request
tool, never part of a pipeline: if the CSV already exists it is not
overwritten — the new draft goes to `chain_assignments.draft.csv` for
comparison. Decisions made during review are recorded in the script's
`OVERRIDES` table.

### Fetching a different set of structures

`fetch_structures.py` takes `--input` to point at any CSV in the same format
as `data/pdb_codes.csv` (columns: `PDB Code`, `description`, `type`):

```bash
./fetch-structures --input path/to/other_codes.csv
```

Downloads and the fetch log still go to the shared `data/raw_pdb/` and
`logs/fetch_log.csv` — codes already on disk are skipped, new codes are added
alongside the existing set. Run `./fetch-structures --help` for all options
(`--outdir`, `--log`, `--force`, `--sleep`, `--retries`).

### Interface area (Phase 2)

`B = ASA(component 1) + ASA(component 2) - ASA(complex)`, computed with FreeSASA
(Lee-Richards, probe 1.4 A, 100 slices) from the same coordinates for all three
areas, using the paper's group radii (`data/radii/`) instead of a built-in
classifier. Components are all chains listed in `chain_assignments.csv`; chains in
neither list are absent from every calculation. Preparation: waters, hydrogens and
occupancy-0.00 atoms removed; highest-occupancy altloc kept; modified residues
(MODRES or peptide-bonded HETATM) treated as protein; every other HETATM group is a
ligand, assigned to a component by evidence (see "Ligand assignment" below). Atoms with no table entry use an
element radius (C/N/O/S: the paper's trigonal values; other elements: FreeSASA's
element table) and every one is written to `logs/radius_fallback_log.csv`.
Residues `GLX`/`ASX` (Glu/Gln and Asp/Asn ambiguity, element `X`) use explicit
per-atom overrides in `data/radii/atom_overrides.csv`: `XE1`/`XE2` (GLX) and
`XD1`/`XD2` (ASX) are both assumed to be oxygen (1.40 A; `XE2`/`XD2` are not
known to be O), and `CD` (GLX) / `CG` (ASX) are trigonal carbon (1.76 A). Each use
is logged in `logs/radius_fallback_log.csv` and counted in `n_radius_fallbacks`.
Only GLX in 4cpa chain I occurs in this dataset (ASX is absent); its CB/CG have no
table entry and take the logged element carbon value.
No parameter is tuned toward the published values.

#### Ligand assignment

Non-protein HETATM groups (cofactors, ions, glycans) are assigned to a component by evidence, never by the
chain letter alone (a chain ID is only a label and can match a polymer chain of the other component).
Ligand residues bonded to each other by LINK records form one cluster, and each cluster is assigned once:

1. A LINK to a polymer residue of exactly one component decides, even if the cluster has more contacts with
   the other component (such a case is flagged). LINKs to both components fall back to the contact count;
   equal counts raise `AmbiguousLigand` for a manual decision.
2. Otherwise the component with more contacts, i.e. more polymer atoms (ATOM atoms plus kept modified-residue
   atoms) within 4.5 A of any ligand atom.
3. If the evidence ties (including no contacts), the chain letter's component breaks the tie; a non-zero tie
   with no chain-letter component raises `AmbiguousLigand`; a ligand-only chain with no contacts is dropped.
4. Ligands on an unlisted polymer chain are dropped (unchanged); their contacts with kept components are
   reported in the log (audit only).

`logs/ligand_assignment_log.csv` records, per cluster, the chain-letter component, the contact counts for both
components, the evidence used, and a flag wherever the chain letter disagrees with the decision.

**What changed and why.** Earlier versions gave a ligand to the component owning its chain letter without
checking where it sits. That misassigned 1got GDP (chain G; 269 contacts with component 1, 0 with component 2)
and 4cpa ZN (LINK to both components, 16 vs 4 contacts). Re-running with the evidence-based rule changed only
those two (B: 1got 3283.6 -> 2489.8 A^2, 4cpa 1193.0 -> 1160.8 A^2; mean B over 72 complexes 1914.6 -> 1903.2).
Before/after details: `results/ligand_rule_change_report.md` (`scripts/ligand_rule_report.py`); tests:
`scripts/test_ligand_assignment.py`. One audit finding is left for a decision: 1agr citrate (chain D, an
unlisted chain) is dropped but has 55 contacts with component 1. HBPLUS (Phase 5a) never receives ligands, so
its results are unchanged.

### Interface hydrogen bonds (Phase 5a)

```bash
./hbond-interfaces [--only 1cho 2ptc] [--hbplus /path/to/hbplus]
```

Runs the licensed HBPLUS program (McDonald & Thornton 1994; **not** included in this repo)
once per complex through `subprocess` and keeps bonds whose donor and acceptor lie in different
components of `chain_assignments.csv`. The executable is found from `--hbplus`, then the
`HBPLUS_EXE` environment variable, then `~/hbplus_build/hbplus`; a folder is searched for a file
named `hbplus`. HBPLUS defaults are used unchanged (D-A <= 3.9 A, H-A <= 2.5 A, D-H-A, H-A-AA and
D-A-AA >= 90 deg; hydrogens added by HBPLUS). Input is a cleaned copy of each structure: listed
chains only, no waters or other HETATM, no hydrogens, highest-occupancy altlocs; only
protein-protein bonds are therefore counted (1tco's FK506 is excluded). Raw HBPLUS output is kept
in `results/hbplus_raw/<code>/` (gitignored).

Outputs: `results/hbond_per_complex.csv` (Nhb vs paper), `results/hbond_table5.csv` (Tables 5A/5B
next to the paper's values), `results/hbond_bonds.csv` (every interface bond, for auditing),
`results/hbond_run_report.md`, `logs/hbond_run_log.csv`. Paper values are read only from
`data/reference/` and are never used in the analysis.

Classification: charged group = side-chain Arg NE/NH1/NH2, Lys NZ, Asp OD1/OD2, Glu OE1/OE2
(His neutral); a bond is charged if either partner is one, and a salt bridge is an N+ / O- pair.
Table 5B fractions count each distinct polar atom once per complex (donor and/or acceptor), pooled
over all complexes (headline); a per-complex mean and a per-bond-slot variant are listed beside it.
The three gift complexes (*1, *2, *3) are not in the PDB and are not run. Deviations from the paper are
reported, not tuned away.

**Results (HBPLUS v3.2, 72 complexes; full detail in `results/hbond_run_report.md`).**
59 of 72 complexes reproduce the paper's Nhb exactly and 63 are within ±1; the mean over all 72
is 10.07 (paper 10.1 over 75). Table 5A bond types (MM 0.247, MS 0.399, SS 0.354) and salt bridges
(0.135) and all Table 5B categories agree with the paper to about 0.02. Known deviations:

- `1mkw`: 1 bond vs 14 in the paper (thrombin / prethrombin-2 co-crystal; interface area is
  ~1283 A^2, so the interface is real but HBPLUS finds one bond). Chain assignment or copy
  should be rechecked.
- `1a0o` (2 vs 5) and `2jel` (10 vs 5) are different entries from the paper's `1a0b` / `1jel`.
- `1tco` (6 vs 8): FK506 bonds are excluded by the protein-protein-only rule.
- Charged vs neutral bonds: 0.47 / 0.53 here vs 0.30 / 0.70 in the paper, although the Arg/Lys
  and Asp/Glu group fractions of Table 5B match. The paper's "charged" definition is probably
  narrower than "either partner is Arg/Lys/Asp/Glu"; no adjustment was made.

### Atom classification (Phase 3)

```bash
./classify-atoms [--only 2ptc 1tco]
./venv/bin/python3 scripts/test_atom_classification.py
```

Reuses Phase 2 unchanged (same preparation, radii, chain assignments, per-atom areas). Interface atom:
`area_alone - area_complex > 1e-6 A^2`. Contact atom: within `r1 + r2 + 0.5 A` of a partner-component atom.
Type B: interface atom accessible when free and with zero accessible area in the complex; C: contact, not
buried; A: interface atom that is not a contact atom. Waters excluded; kept ligands count as non-protein.
Main chain = N, CA, C, O, OXT of protein residues, other protein atoms = side chain. The `r1 + r2 + 2.8 A`
criterion and "buried atoms are contact atoms" are consistency checks only: violators are listed in
`logs/atom_class_anomalies.csv`, never reclassified. Table 3 cells: mean of per-complex values is the
headline, pooled value beside it; "contact" = B+C, "buried" = B; accessible surface is reported as
`accessible_free` (headline) and `accessible_complex`. "Buried with water" rows are deferred.

Figure: `./venv/bin/python3 scripts/plot_atom_classes.py` writes `figures/fig2_atom_class_fractions.png`
(mean per-complex B/C/A fractions by atom count and by area, per group; not the paper's schematic).

Outputs: `results/atom_classes.csv` (every atom, gitignored), `atom_class_per_complex.csv`,
`atom_class_table3.csv` (ours vs `data/reference/paper_table3.csv` with differences),
`atom_class_run_report.md`. Paper values are comparison only.

**Results (72 complexes, after the ligand-rule fix).** Interface atoms 216 vs 211 (paper); contact fraction 0.52
vs 0.51 and contact area 0.77 vs 0.76 agree; main/side-chain area 0.20/0.80 vs 0.19/0.80; accessible surface
(free) 0.23/0.76/0.007 vs 0.22/0.77/0.006. Known deviations (reported, not tuned): buried-atom fraction 0.23 vs
0.35 (area 0.23 vs 0.26); non-protein interface share 0.005 vs 0.004; residues per interface 57 vs 52; per-side
atom counts B/C/A 24/31/53 vs the Figure 2b illustration 29/22/28 (rough check only). 1487 interface atoms
that are buried fail the +0.5 A contact test (they are shaded by partner atoms 0.5-2.8 A beyond contact) and
342 contact atoms lose no surface; none are forced into a class.

## Data provenance

`data/raw_pdb/` is committed to this repo (not just `.gitignore`d and
regenerated) so the exact structures used in the analysis are inspectable
without re-running anything. They are also fully reproducible from
`data/pdb_codes.csv` via `fetch_structures.py`.

Two codes differ from the paper's Table 1, which cites entries that no longer
match the described complex: `1a0b` is the ArcB HPt domain, not CheA–CheY, so
`1a0o` (the Welch et al. CheA–CheY structure) is used; `1jel` was superseded by
`2jel`. `3hfl` and `1a2k` are obsolete at RCSB (replaced by `1YQV` and `5BXQ`)
but are kept as the paper cites them.
