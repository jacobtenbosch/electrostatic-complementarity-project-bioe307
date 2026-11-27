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
- [x] **Phase 4 — Chemical character and amino acid composition**: Table 6 (left columns), Figure 3, Table 4, Figure 4 composition distances (table only)
- [x] **Phase 5a — Interface hydrogen bonds (HBPLUS)**: Nhb per complex, Tables 5A/5B
- [x] **Phase 5b — Interface water molecules**: Nwat per complex for the paper's <= 2.4 A subset
- [x] **Phase 6 — Packing density (Voronoi)**: V/Vo and V'/Vo (Table 6 volume columns), Figure 5
- [x] **Phase 7 — Figures and tables**: Figures 1-6 and Tables 1-6 of the paper, this work vs the paper (reporting only)

## Repository structure

```
ppi-interfaces/
├── data/
│   ├── pdb_codes.csv       # the 72 PDB codes from Table 1, with description/category
│   ├── raw_pdb/            # downloaded structures (one .pdb per code)
│   ├── chain_assignments.csv # reviewed, hand-edited chain -> component split (input to Phase 2)
│   ├── radii/              # paper radius classes, residue/atom -> class lookup, element fallback
│   ├── vo_monomers/        # Phase 6: monomeric X-ray structures for Vo (gitignored, 277 MB; list in reference/vo_monomers.csv)
│   ├── components/         # (future) per-component split structures for ASA comparisons
│   └── reference/          # paper values (Table 1 Nhb, class means, Table 5), comparison only
├── logs/
│   ├── fetch_log.csv       # outcome of each download attempt
│   ├── radius_fallback_log.csv, ligand_assignment_log.csv, modified_residue_log.csv  # Phase 2
├── results/
│   ├── tables/             # Phase 7: table1-6 (.csv, .md, .png) + paper transcriptions + table2_B_check.csv
│   ├── interface_areas.csv # B per complex (Phase 2)
│   ├── ligand_rule_change_report.md
│   └── nslices_sensitivity.csv
├── figures/
│   ├── fig1_interface_area_histogram.{png,pdf}   # Phase 7: fig1-fig6 (+ fig*_supp_*, supp_parity_*), 300 dpi PNG + PDF
│   ├── fig2_atom_classes_schematic.*, fig2_supp_atom_class_fractions.png
│   ├── fig3_*, fig4_*, fig5_*, fig6_interface_renderings.*
│   └── fig6/               # PyMOL renderings and session scripts (.py/.pml) for 1cho, 1dvf, 1got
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
│   ├── test_hbond_classification.py
│   ├── chemical_composition.py  # Phase 4 entry point (Table 6 left columns, Table 4, distances)
│   ├── plot_chemical_character.py  # Figure 3 equivalent
│   ├── test_chemical_composition.py
│   ├── interface_waters.py # Phase 5b entry point (Nwat, interface water molecules)
│   ├── test_interface_waters.py
│   ├── voronoi_cells.py    # Phase 6: cell geometry (pyramid decomposition, both rules, closure check)
│   ├── voronoi_select.py   # Phase 6: select/fetch the monomer set for Vo (RCSB queries)
│   ├── voronoi_vo.py       # Phase 6: Vo tables per rule from monomers + diagnostics
│   ├── voronoi_complex.py  # Phase 6: per-complex cell volumes (cached)
│   ├── voronoi_packing.py  # Phase 6 entry point (V/Vo, V'/Vo, comparison, report)
│   ├── plot_packing.py     # Figure 5 equivalent
│   ├── test_voronoi.py
│   ├── fig_common.py, figs_hist.py, figs_diagrams.py, figs_parity.py, fig6_montage.py  # Phase 7 figure functions
│   ├── tables_p7.py        # Phase 7 table functions
│   ├── make_figures.py, make_tables.py, render_fig6.py  # Phase 7 entry points (render_fig6 drives PyMOL)
│   └── test_figures_tables.py
├── fetch-structures        # wrapper: runs fetch_structures.py via the venv, no activation needed
├── compute-interface-areas # wrapper: runs compute_interface_areas.py via the venv
├── classify-atoms          # wrapper: runs classify_atoms.py via the venv
├── hbond-interfaces        # wrapper: runs hbond_interface.py via the venv
├── chemical-composition    # wrapper: runs chemical_composition.py via the venv
├── interface-waters        # wrapper: runs interface_waters.py via the venv
├── voronoi-packing         # wrapper: runs voronoi_packing.py via the venv
├── make-figures            # wrapper: runs make_figures.py via the venv
├── make-tables             # wrapper: runs make_tables.py via the venv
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

### Interface water molecules (Phase 5b)

```bash
./interface-waters [--only 1cho 2ptc]     # --only writes *.partial.* files only
./venv/bin/python3 scripts/test_interface_waters.py
```

Rule (paper: "within the sum of the van der Waals radii, plus 1 A, of atoms of both proteins"): a water is an
interface water if some atom of component 1 **and** some atom of component 2 satisfy
`d(water O, atom) <= 1.40 + r_atom + 1.0 A` (inclusive, 1e-9 tolerance). Each water counts once. Atoms,
components, ligand assignment and radii are exactly those of Phase 2 (`structure_prep.prepare()`, unchanged); no
earlier-phase file was edited. Waters are read separately in `interface_waters.py` (via the unchanged
`parse_pdb`): oxygen of HOH/DOD only (water hydrogens ignored), occupancy 0.00 dropped, highest-occupancy altloc
kept per (chain, resid, resname). The water's own chain ID plays no role, and a water near only an unselected copy
of the complex fails because those atoms are never tested.

Subset: complexes whose **paper** Table 1 `Res` is <= 2.4 A (2.4 included), taken from
`data/reference/paper_table1_nwat.csv` (all 75 rows transcribed from the paper; the run aborts if the
transcription does not reproduce the paper's mean 18.3, s.d. 11.1, range 3-50, n = 36). That gives 36 of the 72
repo complexes; PDB header resolutions are only audited. 1a0o (paper 1a0b, Res 2.9) and 2jel (paper 1jel, Res
2.8) are outside it. The paper's own 36 include *3 (not in the PDB), so 35 repo complexes have a paper Nwat to
compare against; the 36th is **1jhl** (Res 2.4), for which the paper prints no Nwat and whose file contains no
waters (my Nwat 0; excluded from the paper comparison). Paper values are read only after the calculation.

Outputs: `results/water_per_complex.csv` (my vs paper Nwat, waters in file, B, flags, audit counts),
`results/water_interface_waters.csv` (every interface water, for auditing), `results/water_run_report.md`,
`logs/water_run_log.csv`.

Assumptions and judgement calls (nothing tuned): **r_water = 1.40 A** is an assumption (the paper does not state
it; no sensitivity analysis); partially occupied waters count as 1; ligand atoms count as members of the
component the Phase 2 evidence rule gave them (`n_ligand_dependent` audits waters that pass only because of a
ligand); dropped ligands are not tested.

**Results (36 complexes analysed, 35 with a paper value; details in `results/water_run_report.md`).** On the 35
matched rows the mean is 17.83 (s.d. 11.07) vs 17.97 (11.02) for the paper's values on the same rows (published
18.3 / 11.1 include *3). 18 complexes match exactly, 31 are within +-1 and all 35 within +-3 (per-complex r with
the paper 0.997). The largest differences are +-2 (1cho +2, 1dan +2, 1dhk -2, 1gua -2). Nwat vs B: r = 0.46
(paper about 0.5); 0.94 waters per 100 A^2 (paper about 1). Audit notes: only one interface water depends on a
ligand (1tx4); no interface water carries an unselected chain ID; the header audit disagrees with the paper's Res
about the cutoff for 1mlc (paper 2.1, header 2.50) and 1nmb (paper 2.5, header 2.20), and the paper's Res decides.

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

### Chemical character and amino acid composition (Phase 4)

```bash
./chemical-composition [--only 2ptc 1tco]       # --only writes *.partial.* files only
./venv/bin/python3 scripts/plot_chemical_character.py
./venv/bin/python3 scripts/test_chemical_composition.py
```

Reads `results/atom_classes.csv` (Phase 2/3 per-atom areas, nothing recomputed; the run fails if a
complex's interface-area total differs from B in `interface_areas.csv`). Interface area of an atom =
`area_alone - area_complex`.

*Atom types* (the paper allots chemical groups, not atoms; these atom rules are this project's choice):
charged = Arg NE/NH1/NH2/CZ, Lys NZ, Asp CG/OD1/OD2, Glu CD/OE1/OE2 (His and chain termini are not charged);
neutral polar = every other N/O/S atom of protein residues plus backbone C, Asn CG, Gln CD; non-polar = all
other carbons. Modified residues use the rules of their parent (`logs/modified_residue_log.csv`) when the atom
name exists there, else an element rule (C non-polar; N, O, S, P, Se polar); UNK uses backbone name rules plus
the element rule; GLX: CB, CG non-polar, CD/XE1/XE2 neutral polar. Every such atom is listed in
`logs/chemical_fallback_log.csv`. Non-protein groups are a separate fourth column: percentages are shares of the
TOTAL interface area, so the three types sum to 100 minus `non_protein_pct`.

*Composition*: each residue contributes all its atoms to its residue type (parent for modified residues; UNK,
GLX and non-protein groups -> Others). Column B = share of interface area, column A = share of the complexes'
accessible area (`area_complex`, all atoms of both components). Ratio = (R+K+D+E)/(I+L+V+F+M) of the column
sums. Distances: f = sqrt((1/19) sum_i (f_i - f_i')^2) over the 20 types, percent; the oligomer columns of
Table 4 (Janin et al. 1988) are copied from `data/reference/paper_table4.csv` as inputs, and the three
oligomer-only distances are recomputed from them as an implementation check.

Averages: headline = mean of per-complex values, pooled value beside it; SD = sample SD (ddof=1; the paper does
not say). Table 6 groups come from `type` in `chain_assignments.csv` (A protease-inhibitor, B large, C
antibody-antigen, D enzyme complexes, E G-proteins, F misc); paper mean/SD per group are computed here from the
matched Table 6 rows (paper codes 1a0b/1jel = repo 1a0o/2jel; gift complexes *1-*3 have no repo data and are left out).

Outputs: `results/chemical_character_per_complex.csv`, `chemical_character_table6.csv` (per complex, group
means/SD, Pearson correlations, paper text reference rows), `aa_composition_per_complex.csv` (long),
`aa_composition_table4.csv`, `aa_distances.csv`, `chemical_run_report.md`,
`figures/fig3_chemical_character_histograms.png` (three histograms, stacked by group, bin width 2 %).
No pass/fail thresholds: differences are reported only.

**Results (72 complexes).** Table 6, mean of complexes, ours vs paper: non-polar/neutral polar/charged
55.3/29.3/14.9 vs 55.8/28.8/14.8 (text: 56/29/15); interface atoms 215.6 vs 210.4. Per-complex Pearson r with
the paper: 0.971 / 0.979 / 0.981 (non-polar / polar / charged), 0.985 (interface atoms). Largest group
differences are small (non-polar -1.5 for large protease complexes, interface atoms +7 to +9 for
antibody-antigen, enzyme and misc). Table 4: Arg is the largest interface contribution (10.4 vs 10.1);
aromatic share interface/surface 21.9/8.9 (paper 21/8), aliphatic 16.3/11.3 (17/11); Ratio surface/interface
2.7/1.3 (2.9/1.3). Distances (ours vs paper): surface-interface 2.55 vs 2.6, surface-oligomer surface 1.30 vs
1.2, interface-oligomer interface 2.00 vs 1.9, interface-oligomer interior 2.66 vs 2.6; oligomer-only 3.66, 3.90,
1.34 vs 3.7, 3.9, 1.3.
Deviations (reported, not tuned): contact/buried non-polar share is 57/59 % by area but 55/54 % by atom count
vs the paper's 58/63 % (the paper does not say area or count; both are reported); accessible-surface non-polar
51.8 % vs 53 %; the 57/24/19 small-globular-protein reference is copied unchanged and differs from our complex
surface (51.8/30.3/17.1) by construction; negative charged share 6.2 % (interface) and 8.9 % (surface) vs 6.7 and
9.1 %. Parent-residue rules mean PCA (parent Glu in one case) and CGU (Gla) atoms follow Glu's charged rule where the
atom name exists; their extra atoms use the element rule.

### Packing density, V/Vo and V'/Vo (Phase 6)

```bash
./venv/bin/python3 scripts/test_voronoi.py        # geometry tests 1-7 + smoke test on 2ptc (run first)
./venv/bin/python3 scripts/voronoi_select.py query|fetch|finalize   # one-off: monomer set for Vo
./venv/bin/python3 scripts/voronoi_vo.py          # Vo tables per rule (cached, ~2 min)
./voronoi-packing [--only 1cho 2ptc] [--rule radical|bisector|both] [--force]   # default radical; --only writes *.partial.* only
```

Method (Lo Conte et al. 1999, "Atomic packing at interfaces"; Richards 1974 surveyor method). For each atom the cell
is the intersection of half-spaces from neighbouring atoms (scipy `HalfspaceIntersection` supplies only the vertices);
the volume is the sum over faces of (1/3) x face area x perpendicular distance from the nucleus, computed here
(`scripts/voronoi_cells.py`) and cross-checked against `ConvexHull.volume` of the same cell. Two tessellation rules, each with
its own full pipeline and its own Vo (a rule's V is never divided by the other's Vo): **bisector** (plane at the midpoint,
radii ignored) and **radical plane** (distance (d^2 + ri^2 - rj^2)/(2d) from atom i, Phase 2 radii, water O 1.40 A). A
cell is *ok* only if no bounding-box face is active and atoms beyond the neighbour cutoff provably cannot clip it
(cutoff 8 A, doubled to 16 and 32 A as needed); otherwise it is *open*. A radical cell whose nucleus lies outside its cell
(a plane distance <= 0) is *invalid_nucleus*, and a cell where pyramid sum and hull differ by more than 1e-6 is
*numerical*; neither kind is given a volume, they are counted and excluded, never repaired.

* **V/Vo**: type-B atoms (Phase 3, read from `atom_classes.csv`, re-derived and asserted atom by atom, plus B from
  `interface_areas.csv`) tessellated with the complex atoms of `structure_prep.prepare()` unchanged. V = sum of cell volumes of
  the protein B atoms with an ok cell and a usable Vo; Vo_total = sum of the matching Vo; ligand atoms are excluded from both
  and counted. %B = interface area of those atoms / B.
* **V'/Vo** (paper Table 1 Res <= 2.4 A, 36 repo complexes, 35 with a paper value; 1jhl has no waters): FreeSASA is re-run on
  complex + all reported waters (Phase 5b reading, r = 1.40 A). The V' atom set = interface atoms (no-water interface) with
  zero accessible area in that calculation, asserted to contain every type-B atom. Waters are neighbours only (no volume).
  **Assumption:** %B' = no-water interface area of the whole V' set / B (`pctBp`; `pctBp_used` restricts to atoms entering the ratio).
* **Vo**: mean cell volume per (residue, atom name) of atoms with zero accessible area in an isolated monomer and an ok cell,
  tessellating the monomer's protein atoms only. Modified residues follow the parent rule. Dropped from Vo: the first/last 2
  residues of the chain, residues beside a chain break, residues missing a heavy atom. Flagged LOW_N for n < 100; n < 30 is "no
  usable Vo" (none occurred except for atoms with no standard-residue equivalent). Monomers: RCSB X-ray, resolution <= 1.6 A
  and R-free <= 0.22, one protein chain and one polymer entity, 80-500 residues, <= 3 non-polymer instances, <= 5 %
  unobserved residues, first biological assembly a single copy (REMARK 350), one entry per 30 % sequence-identity cluster
  (best resolution first), clusters of the 72 complexes (and of 1YQV/5BXQ, the replacements of 1a2k/3hfl) excluded, capped at
  450. The cap makes the set 0.64-1.2 A; 16 entries had no PDB-format file and 69 failed the monomer check, leaving 365
  (`data/reference/vo_monomers.csv`; candidates `vo_candidates.csv`); 4p3r has occupancy 0.00 on every atom of its first
  model and is skipped, so Vo uses 364 monomers (167 (residue, atom) entries, 239,417 interior atoms). Altlocs are chosen per
  (chain, resid) here (not per residue name as in `prepare()`), because alternate modified residues at one site (2ci1 KOR/K1R)
  otherwise leave coincident atoms in the tessellation (found as a pyramid-vs-hull mismatch). The monomer prep is a small new
  function in `voronoi_vo.py` since `prepare()` needs two components.
* Groups follow Phase 4 (`type` in `chain_assignments.csv`, 1a0o = 1a0b, 2jel = 1jel); headline = mean of per-complex values,
  pooled beside it, sample s.d. Paper values are read only after the calculation; nothing is tuned.

**Adopted rule: radical plane** (the default of `./voronoi-packing`; `--rule both` or `--rule bisector` reproduce the bisector pipeline). The comparison run with both rules is kept as `results/voronoi_run_report_both_rules.md`, `voronoi_per_complex_both_rules.csv` and `figures/fig5_packing_density_both_rules.png`; the numbers below are from that run.

Outputs: `results/voronoi_per_complex.csv` (the selected rule(s) with n buried / used / excluded by reason, %B, %B', resolution,
group, paper values), `voronoi_group_stats.csv`, `voronoi_rule_comparison.csv`, `vo_table_<rule>.csv`, `vo_diagnostics.{csv,md}`,
`voronoi_atoms.csv` (per-atom volumes, gitignored), `voronoi_run_report.md` (with the recommendation, `voronoi_recommendation.md`),
`logs/voronoi_run_log.csv`, `logs/vo_run_log.csv`, `figures/fig5_packing_density.png` (V/Vo and V'/Vo, both rules; %B' > 60 black;
paper's per-complex values as an outline and its mean as a dashed line). Per-complex geometry is cached in `cache/` (gitignored,
keyed by a hash of the code and inputs; `--force` recomputes); a full 72-complex run takes about 20 s once cached or built.

**Results (72 complexes; `results/voronoi_run_report.md`).** Validity: all 3,423 buried-atom cells and 4,235 V' cells are closed
and valid under both rules (no open, invalid-nucleus or numerical cells); pyramid vs hull agree to <= 3e-8. Vo CV 0.086 (radical)
vs 0.091 (bisector), split-half difference 0.50 % vs 0.53 %. Mean V/Vo (bisector / radical): 0.996 / 0.998 (s.d. 0.030 / 0.027)
vs the paper's 1.01 (0.02 in the table, 0.06 in the text); mean V'/Vo 0.987 / 1.008 (s.d. 0.023 both) vs 1.00 (0.02). Per-complex
Pearson r with the paper: V/Vo 0.68 / 0.81, V'/Vo 0.77 / 0.91. Mean %B 22.7 (paper 26), %B' 49.7 (paper 59); 9 complexes have
%B' > 60 (paper 17). Resolution trend: mean V/Vo 0.987 / 0.989 at <= 2.0 A and 1.003 / 1.006 at >= 2.5 A (paper 1.004 and 1.016),
the same sign and a similar step but a level about 0.015 lower; r with resolution 0.19 / 0.20. **Recommendation: radical plane**,
from tiers 2-3 of the priority order since validity (tier 1) and the resolution trend (tier 4) do not separate the rules; the
evidence is modest (see the report). Deviations (reported, not tuned): the buried-atom fraction (Phase 3: 0.23 vs 0.35) lowers
%B and %B' and the number of atoms in each ratio; the offset of about -0.015 in V/Vo is expected from our own monomer-derived Vo;
fewest-atom complexes (2pcc n = 8, 1mkw n = 10, 1a0o n = 13) give noisy ratios; V' atoms sit among waters while Vo has none.

### Figures and tables (Phase 7)

```bash
./make-tables                          # results/tables/table1..6 (.csv, .md, .png)
./make-figures [--only fig1 ... fig6 supp] [--render-fig6]    # figures/fig1..fig6, fig*_supp_*, supp_parity_*
./venv/bin/python3 scripts/test_figures_tables.py            # cell-by-cell checks against the source CSVs
```

Presentation only: every number is read from `results/`, `data/reference/` and `data/chain_assignments.csv`; paper values appear only as overlays or
side-by-side columns and never change a result. All figures are redrawn from this project's data (flat 2D bars, 300 dpi PNG + PDF); n = 72
(groups 24 / 17 / 31) is stated in each caption and the 3 gift complexes (*1-*3) appear as "n/a (not in PDB)". Paper codes are shown in the tables
(1a0o = 1a0b, 2jel = 1jel marked with a dagger). Figure 6 is rendered with the PyMOL app (`/Applications/PyMOL.app/Contents/MacOS/PyMOL -cq`, no
extra Python dependency; `scripts/render_fig6.py --pymol PATH` overrides the path; `figures/fig6/*_session.py` and `.pml` are the kept session scripts).

Where figures and tables deviate from the paper:
- Fig 1: bins of 200 A^2 start at multiples of 200 (paper axis is offset by 100); small/standard/large counts use cut-offs 1200 / 2000 A^2 (4 / 49 / 19 here vs 3 / 52 / 20).
- Fig 2: the paper's schematic is redrawn as an original figure that draws this work's mean per-side counts B/C/A = 24/31/53 (paper illustration 29/22/28); the former data chart is kept as `fig2_supp_atom_class_fractions.png`.
- Fig 3: main figure uses the paper's 5 % bins (x labels are lower edges); the 2 % version is `fig3_supp_chemical_character_2pct`.
- Fig 5: radical-plane rule, 0.01 bins; (b) has n = 35 (1jhl has no waters in its file; the paper's 36 include *3); the two-rule figure is `fig5_supp_packing_both_rules.png`.
- Fig 6: three panels (1cho, 1dvf, 1got); the *3 panel is omitted because *3 is not in the PDB; PyMOL instead of GRASP; the grey surface is the back component carved to 3.5 A around its interface atoms.
- Table 1: paper B column transcribed from the PDF (`results/tables/paper_table1_B_transcribed.csv`, checked against the published group means, used only as a comparison column). Table 2 (paper text transcribed): the B column is this work's; with it 18 of the 19 available complexes exceed 2000 A^2, 1aip (1904 A^2; paper 2940) does not, and *3 is n/a (`table2_B_check.csv`). Table 3: "buried with water" rows are not computed (paper values shown). Table 5: known charged/neutral deviation footnoted. Table 6: radical rule; 1jhl's V'/Vo is without solvent (marked).
- `figures/fig1..fig5*.png` replace the Phase 2-6 versions of the same names (Phase 1-6 results and scripts are unchanged).
- Supplementary `supp_parity_*.png`: this work vs the paper per complex (r, mean difference, identity line, outliers labelled). The B parity shows the largest single discrepancy: 1aip (1904 vs 2940 A^2).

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
