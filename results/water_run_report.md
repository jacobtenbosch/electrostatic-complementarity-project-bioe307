# Phase 5b run report: interface water molecules (Nwat)

Generated 2026-11-09T00:34:13+00:00

## Subset

- Rule: paper Table 1 Res <= 2.4 A (2.4 included), from `data/reference/paper_table1_nwat.csv`; PDB header resolutions are audited only.
- Paper rows with Res <= 2.4: 37 (including *3, which is not in the PDB and is not run). In the repo: 36.
- Analysed: 36 of 36; failed: 0. With a paper Nwat to compare against: 35.
- Complexes in the subset without a paper Nwat: 1jhl (the paper prints none for them; they are left out of every paper comparison).
- Substituted entries 1a0o (paper 1a0b) and 2jel (paper 1jel): paper Res 2jel 2.8, 1a0o 2.9, so both are outside the <= 2.4 A subset and are not analysed.
- Gift complexes *1, *2 (Res 2.8) are outside the subset; *3 (Res 1.7, Nwat 31) is inside the paper's 36 but not in the PDB, so it is not run.


Reference transcription check (aborts the run on mismatch):

- rows 75, with Nwat 36 (paper 36), rows with Res <= 2.4: 37
- mean 18.33 (paper 18.3), sd 11.07 (paper 11.1), range 3-50 (paper 3-50)
- protease-inhibitor n=16 mean 14.56 sd 4.66 (paper 14.6 / 4.7)

## Header resolution audit (audit only; never used to change the subset)

- 1mlc: paper Res 2.1, PDB header 2.5: paper subset, header would say outside
- 1nmb: paper Res 2.5, PDB header 2.2: outside paper subset, header would say inside
- Audited complexes: 72.

## Nwat: mine vs paper

| set | n | mine mean (s.d.) | paper mean (s.d.) | mine range | paper range |
|---|---|---|---|---|---|
| matched rows (like for like) | 35 | 17.83 (11.07) | 17.97 (11.02) | 3-51 | 3-50 |
| published (incl. *3) | 36 | n/a | 18.3 (11.1) | n/a | 3-50 |

Mean difference (mine - paper): -0.14; mean absolute difference 0.60.
Exact match: 18 of 35; within +-1: 31; within +-3: 35.
Pearson r (mine vs paper, per complex): 0.997.

### Largest differences (|mine - paper|, ranked)

| code | class | mine | paper | diff | waters in file | B (A^2) | flags |
|---|---|---|---|---|---|---|---|
| 1cho | protease-inhibitor | 19 | 17 | +2 | 221 | 1466.738 |  |
| 1dan | large | 30 | 28 | +2 | 239 | 3474.322 |  |
| 1dhk | enzyme complexes | 35 | 37 | -2 | 322 | 3061.075 |  |
| 1gua | G-proteins | 5 | 7 | -2 | 89 | 1293.931 |  |
| 1mct | protease-inhibitor | 12 | 13 | -1 | 135 | 1511.82 |  |
| 1tgs | protease-inhibitor | 17 | 18 | -1 | 162 | 1682.267 |  |
| 1ppf | protease-inhibitor | 17 | 18 | -1 | 272 | 1324.361 |  |
| 2sni | protease-inhibitor | 11 | 10 | +1 | 168 | 1630.695 |  |
| 1stf | protease-inhibitor | 12 | 13 | -1 | 142 | 1668.621 |  |
| 4htc | large | 37 | 38 | -1 | 262 | 3312.454 |  |
| 1mlc | antibody-antigen | 6 | 7 | -1 | 210 | 1392.502 | HEADER_RES_DISAGREES |
| 1osp | antibody-antigen | 26 | 27 | -1 | 328 | 1476.337 |  |
| 1brs | enzyme complexes | 33 | 32 | +1 | 513 | 1559.532 |  |
| 1tx4 | G-proteins | 51 | 50 | +1 | 497 | 2280.404 |  |
| 1gg2 | G-proteins | 11 | 10 | +1 | 348 | 2342.349 |  |

## Relation to interface area

- Pearson r (Nwat vs B), matched rows (35): 0.460 (paper text: about 0.5).
- Waters per 100 A^2 (sum Nwat / sum B x 100), matched rows: 0.94 (paper: about 1.0); mean of per-complex ratios: 0.97.
- All analysed rows (36, includes complexes without a paper value): r = 0.475, 0.92 waters per 100 A^2.

## Audit counts

- Interface waters that pass only because ligand atoms are counted: 1tx4 (1)
- Interface waters whose own chain ID is an unselected chain (counted, per the rule): none

## Assumptions and judgement calls (reported, nothing tuned)

- r_water = 1.4 A, fixed; the paper does not state it. No sensitivity analysis.
- Cutoff d(O, atom) <= 1.4 + r_atom + 1.0 A, inclusive with a 1e-09 tolerance; r_atom is the Phase 2 radius (paper group radii; logged element fallbacks for other atoms).
- Atoms tested are those of structure_prep.prepare(): selected chains only, modified residues as protein, ligands in the component the Phase 2 evidence rule gave them, dropped ligands absent.
- A water near only an unselected copy of a complex fails; the water's own chain ID is ignored.
- Waters: oxygen of HOH/DOD only; occupancy 0.00 dropped; highest-occupancy altloc per (chain, resid, resname); each water counts once regardless of occupancy or number of contacts.
- Paper values are read only for the comparison after the calculation. The paper's mean/s.d. here are recomputed from the matched rows; the published 18.3 / 11.1 include *3 (31).
