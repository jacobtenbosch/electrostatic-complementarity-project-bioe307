# Phase 4 run report — chemical character (Table 6) and amino acid composition (Table 4)

Complexes processed: 72; failed: 0.
Per-atom areas are the Phase 2/3 values in results/atom_classes.csv (nothing recomputed). Percentages are shares of the TOTAL interface area; non-protein groups are a fourth column, so the three types sum to 100 minus non_protein_pct. Headline = mean of per-complex values, pooled beside it; SD is the sample SD (ddof=1; the paper does not say which it used). Atom-level type rules are this project's choice (the paper allots chemical groups, not atoms).

## Table 6 (left columns): mean of per-complex values, ours vs paper
(paper mean/SD computed here from the matched rows of paper_table6.csv; gift complexes excluded)

| section | group | n | quantity | ours mean | ours SD | ours pooled | paper mean | paper SD | diff |
|---|---|---|---|---|---|---|---|---|---|
| A | protease-inhibitor | 19 | nonpolar_pct | 60.2 | 4.1 | 60.1 | 60.9 | 4.3 | -0.7 |
| A | protease-inhibitor | 19 | polar_pct | 30.4 | 3.7 | 30.5 | 29.3 | 3.1 | 1.1 |
| A | protease-inhibitor | 19 | charged_pct | 9.3 | 4.0 | 9.4 | 9.4 | 4.0 | -0.0 |
| A | protease-inhibitor | 19 | interface_atoms | 174.0 | 18.2 |  | 170.2 | 15.9 | 3.8 |
| B | large | 5 | nonpolar_pct | 52.9 | 1.6 | 52.9 | 54.4 | 1.8 | -1.5 |
| B | large | 5 | polar_pct | 27.0 | 3.5 | 26.7 | 25.8 | 3.4 | 1.2 |
| B | large | 5 | charged_pct | 20.0 | 3.0 | 20.2 | 19.6 | 3.9 | 0.4 |
| B | large | 5 | interface_atoms | 346.2 | 52.2 |  | 348.0 | 49.3 | -1.8 |
| C | antibody-antigen | 17 | nonpolar_pct | 49.6 | 4.4 | 49.7 | 49.6 | 4.3 | -0.1 |
| C | antibody-antigen | 17 | polar_pct | 34.6 | 6.0 | 34.5 | 34.6 | 5.9 | -0.1 |
| C | antibody-antigen | 17 | charged_pct | 15.3 | 5.5 | 15.3 | 15.2 | 5.5 | 0.1 |
| C | antibody-antigen | 17 | interface_atoms | 192.9 | 29.8 |  | 185.0 | 30.1 | 7.9 |
| D | enzyme complexes | 8 | nonpolar_pct | 54.0 | 5.4 | 53.7 | 55.1 | 5.5 | -1.1 |
| D | enzyme complexes | 8 | polar_pct | 24.7 | 6.0 | 25.7 | 24.4 | 5.3 | 0.3 |
| D | enzyme complexes | 8 | charged_pct | 20.6 | 5.9 | 19.8 | 20.4 | 5.8 | 0.2 |
| D | enzyme complexes | 8 | interface_atoms | 222.8 | 80.5 |  | 213.5 | 76.4 | 9.2 |
| E | G-proteins | 11 | nonpolar_pct | 55.6 | 5.7 | 55.9 | 56.0 | 5.8 | -0.4 |
| E | G-proteins | 11 | polar_pct | 25.1 | 2.7 | 25.2 | 24.7 | 2.3 | 0.4 |
| E | G-proteins | 11 | charged_pct | 19.1 | 4.1 | 18.6 | 18.8 | 4.3 | 0.2 |
| E | G-proteins | 11 | interface_atoms | 265.0 | 123.5 |  | 264.0 | 117.1 | 1.0 |
| F | misc | 12 | nonpolar_pct | 57.3 | 7.5 | 56.8 | 57.4 | 7.1 | -0.1 |
| F | misc | 12 | polar_pct | 28.0 | 6.3 | 27.0 | 27.8 | 6.7 | 0.2 |
| F | misc | 12 | charged_pct | 13.2 | 7.7 | 14.3 | 13.5 | 7.4 | -0.3 |
| F | misc | 12 | interface_atoms | 209.2 | 96.9 |  | 201.8 | 95.5 | 7.4 |
| all | all complexes | 72 | nonpolar_pct | 55.3 | 6.4 | 55.0 | 55.8 | 6.4 | -0.5 |
| all | all complexes | 72 | polar_pct | 29.3 | 6.0 | 28.8 | 28.8 | 5.9 | 0.5 |
| all | all complexes | 72 | charged_pct | 14.9 | 6.6 | 15.6 | 14.8 | 6.5 | 0.1 |
| all | all complexes | 72 | interface_atoms | 215.6 | 82.8 |  | 210.4 | 81.9 | 5.2 |

Per-complex Pearson correlation, ours vs paper (summary only):

| quantity | n | r | p |
|---|---|---|---|
| nonpolar_pct | 72 | 0.971 | 0.0000 |
| polar_pct | 72 | 0.979 | 0.0000 |
| charged_pct | 72 | 0.981 | 0.0000 |
| interface_atoms | 72 | 0.985 | 0.0000 |

Reference rows from the paper's text (ours = mean of complexes):

| quantity | ours mean | ours pooled | paper | diff |
|---|---|---|---|---|
| interface non-polar share of area (text 56%) | 55.3 | 55.0 | 56.0 | -0.7 |
| interface neutral polar share of area (text 29%) | 29.3 | 28.8 | 29.0 | 0.3 |
| interface charged share of area (text 15%) | 14.9 | 15.6 | 15.0 | -0.1 |
| contact atoms (B+C) non-polar, share of their area (text 58%) | 57.1 | 56.9 | 58.0 | -0.9 |
| contact atoms (B+C) non-polar, share of atom count (text 58%) | 54.6 | 54.4 | 58.0 | -3.4 |
| buried atoms (B) non-polar, share of their area (text 63%) | 58.8 | 59.5 | 63.0 | -4.2 |
| buried atoms (B) non-polar, share of atom count (text 63%) | 53.8 | 53.7 | 63.0 | -9.2 |
| interface negative (Asp,Glu) charged groups, % of interface area (text 6.7%) | 6.2 | 6.8 | 6.7 | -0.5 |
| accessible surface negative (Asp,Glu) charged groups, % (text 9.1%) | 8.9 | 9.4 | 9.1 | -0.2 |
| accessible surface of complexes non-polar (text 53%) | 51.8 | 51.7 | 53.0 | -1.2 |
| small globular proteins reference non-polar (text 57) | 51.8 | 51.7 | 57.0 | -5.2 |
| small globular proteins reference neutral polar (text 24) | 30.3 | 29.6 | 24.0 | 6.3 |
| small globular proteins reference charged (text 19) | 17.1 | 17.8 | 19.0 | -1.9 |
| interface positive (Arg,Lys) charged groups, % of area (no paper value) | 8.7 | 8.9 |  |  |
| accessible surface positive (Arg,Lys) charged groups, % (no paper value) | 8.2 | 8.5 |  |  |
| accessible surface neutral polar (no paper value for the complexes) | 30.3 | 29.6 |  |  |
| accessible surface charged (no paper value for the complexes) | 17.1 | 17.8 |  |  |

## Table 4 (all complexes, then groups): ours (mean of complexes) vs paper

A = % of accessible surface in the complexes, B = % of interface area.

| residue | A ours | A pooled | A paper | B ours | B pooled | B paper | PI A/B ours | AB A/B ours | Oth A/B ours |
|---|---|---|---|---|---|---|---|---|---|
| ALA | 4.2 | 4.0 | 4.0 | 2.9 | 2.7 | 2.6 | 4.9/2.4 | 3.1/2.0 | 4.2/3.8 |
| ARG | 8.7 | 8.9 | 8.9 | 10.4 | 10.4 | 10.1 | 7.7/11.9 | 8.4/9.5 | 9.7/9.6 |
| ASN | 6.7 | 6.2 | 6.2 | 5.9 | 5.7 | 5.5 | 8.4/3.6 | 6.0/10.3 | 5.7/5.2 |
| ASP | 6.7 | 7.0 | 7.1 | 4.8 | 5.0 | 5.2 | 5.6/2.0 | 6.4/7.2 | 7.8/5.7 |
| CYS | 0.8 | 0.7 | 0.7 | 1.6 | 1.7 | 1.5 | 1.2/3.6 | 0.7/0.0 | 0.6/0.9 |
| GLN | 6.0 | 5.9 | 6.0 | 4.3 | 4.3 | 4.2 | 5.9/4.0 | 6.4/3.8 | 5.9/4.7 |
| GLU | 9.2 | 9.7 | 9.8 | 5.3 | 5.9 | 6.1 | 6.9/4.5 | 6.7/3.9 | 12.4/6.8 |
| GLY | 4.8 | 4.6 | 4.5 | 4.7 | 4.5 | 4.6 | 5.3/5.7 | 5.9/6.1 | 3.7/3.2 |
| HIS | 2.0 | 2.0 | 1.9 | 3.5 | 3.6 | 3.6 | 1.6/4.1 | 1.4/1.3 | 2.6/4.3 |
| ILE | 2.4 | 2.3 | 2.4 | 4.1 | 4.1 | 4.2 | 2.5/5.0 | 1.7/2.1 | 2.6/4.4 |
| LEU | 4.2 | 4.1 | 4.1 | 5.6 | 5.7 | 5.5 | 4.4/7.2 | 3.4/3.1 | 4.5/5.7 |
| LYS | 11.2 | 11.5 | 11.8 | 6.7 | 6.5 | 6.7 | 10.6/5.3 | 11.3/6.7 | 11.8/7.8 |
| MET | 1.1 | 1.2 | 1.2 | 3.0 | 3.1 | 3.2 | 0.6/3.5 | 0.6/1.0 | 1.8/3.7 |
| PHE | 2.2 | 2.0 | 2.0 | 4.3 | 4.3 | 4.4 | 2.5/4.7 | 1.3/2.4 | 2.4/5.0 |
| PRO | 5.2 | 5.2 | 5.1 | 4.1 | 3.9 | 4.0 | 5.4/5.1 | 5.2/1.9 | 5.0/4.6 |
| SER | 8.4 | 8.3 | 8.4 | 5.5 | 5.4 | 5.5 | 9.2/5.7 | 13.0/7.4 | 5.1/4.2 |
| THR | 7.1 | 7.2 | 7.3 | 5.2 | 5.0 | 5.1 | 7.0/4.9 | 9.6/5.7 | 5.7/5.1 |
| TRP | 1.3 | 1.3 | 1.3 | 4.4 | 4.6 | 4.5 | 1.2/5.1 | 1.6/6.3 | 1.1/2.7 |
| TYR | 3.6 | 3.3 | 3.2 | 9.7 | 9.2 | 9.1 | 4.8/7.5 | 3.2/17.8 | 2.8/7.0 |
| VAL | 3.6 | 3.6 | 3.5 | 3.7 | 3.7 | 3.8 | 3.6/4.1 | 3.5/0.9 | 3.6/4.9 |
| Others | 0.8 | 0.9 | 0.7 | 0.5 | 0.6 | 0.6 | 0.7/0.1 | 0.9/0.5 | 0.8/0.8 |
| Ratio(charged/hydrophobic) | 2.7 | 2.8 | 2.9 | 1.3 | 1.3 | 1.3 | 2.3/1.0 | 3.2/2.9 | 2.8/1.3 |
| aromatic(H+Y+F+W) | 8.9 | 8.6 | 8.0 | 21.9 | 21.6 | 21.0 | 10.0/21.4 | 7.5/27.8 | 8.9/19.1 |
| aliphatic(L+I+V+M) | 11.3 | 11.3 | 11.0 | 16.3 | 16.7 | 17.0 | 11.2/19.8 | 9.1/7.2 | 12.5/18.7 |
| charged(R+K+D+E) | 35.9 | 37.2 |  | 27.2 | 27.9 |  | 30.8/23.8 | 32.7/27.3 | 41.7/29.8 |

Largest single interface contribution (all complexes, mean): ARG 10.4% (paper: ARG 10.1%).

## Figure 4 composition distances f = sqrt((1/19) sum (f_i - f_i')^2), 20 types, percent

| pair | ours | ours (pooled) | paper | diff | from paper columns |
|---|---|---|---|---|---|
| complexes_surface - complexes_interface | 2.55 | 2.60 | 2.6 | -0.05 | 2.60 |
| complexes_surface - oligomers_surface | 1.30 | 1.22 | 1.2 | 0.10 | 1.19 |
| complexes_interface - oligomers_interface | 2.00 | 1.95 | 1.9 | 0.10 | 1.96 |
| oligomers_surface - oligomers_interface | 3.66 |  | 3.7 | -0.04 | 3.66 |
| oligomers_surface - oligomers_interior | 3.90 |  | 3.9 | -0.00 | 3.90 |
| oligomers_interface - oligomers_interior | 1.34 |  | 1.3 | 0.04 | 1.34 |
| complexes_interface - oligomers_interior | 2.66 | 2.61 | 2.6 | 0.06 | 2.60 |

## Fallback-rule atoms (105; per-atom list in logs/chemical_fallback_log.csv)

- CCS: atom not in parent CYS: element rule (C): 2 atoms
- CCS: atom not in parent CYS: element rule (O): 2 atoms
- CGU: atom not in parent GLU: element rule (C): 18 atoms
- CGU: atom not in parent GLU: element rule (O): 36 atoms
- GLX: GLX explicit rule: 5 atoms
- HIC: atom not in parent HIS: element rule (C): 2 atoms
- MSE: atom not in parent MET: element rule (SE): 17 atoms
- PCA: atom not in parent GLN: element rule (O): 1 atoms
- PCA: atom not in parent GLU: element rule (O): 1 atoms
- SEP: atom not in parent SER: element rule (O): 3 atoms
- SEP: atom not in parent SER: element rule (P): 1 atoms
- TPO: atom not in parent THR: element rule (O): 3 atoms
- TPO: atom not in parent THR: element rule (P): 1 atoms
- UNK: UNK: element rule (C): 13 atoms

Notes: modified residues use their parent's rules when the atom name exists there (e.g. PCA with parent GLU gets the Glu carboxylate rule for CD); Asp/Glu/Arg/Lys charged groups only, His is not charged; chain termini are not treated as charged.
