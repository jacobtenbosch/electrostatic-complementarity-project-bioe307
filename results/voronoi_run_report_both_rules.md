# Phase 6 run report: Voronoi packing density (V/Vo, V'/Vo)

Generated 2026-11-12T20:43:41+00:00

Complexes analysed: 72; failed: 0. Rules: bisector, radical. Vo from the monomer set listed in `data/reference/vo_monomers.csv` (365 entries; entries skipped by the builder are named in section 2), separate Vo per rule.


Definitions (assumptions stated, nothing tuned):
- V: sum of cell volumes of type-B protein atoms (Phase 3 class B) with a closed cell and a usable Vo (n >= 30 interior atoms in the monomer set); Vo_total = sum of the matching Vo; ligand atoms are excluded from both. %B = interface area of those atoms / B.
- V': V' atom set = interface atoms (no-water interface per Phase 3) with zero accessible area in complex + all reported waters (same water reading as Phase 5b, r = 1.40 A); waters are neighbours only. Ratio over the protein atoms of that set with ok cells and a Vo. %B' = no-water interface area of the whole V' set / B (`pctBp`); `pctBp_used` restricts to atoms entering the ratio.
- Subset: paper Table 1 Res <= 2.4 A (as Phase 5b); 1jhl has no waters (V' = V, flagged).

## 1. Geometric validity

| metric | bisector | radical | note |
|---|---|---|---|
| V (type B atoms): protein atoms tessellated | 3423 | 3423 |  |
| V (type B atoms): cells ok | 3423 | 3423 |  |
| V (type B atoms): cells open | 0 | 0 |  |
| V (type B atoms): cells invalid_nucleus | 0 | 0 |  |
| V (type B atoms): cells degenerate | 0 | 0 |  |
| V (type B atoms): cells numerical | 0 | 0 |  |
| V (type B atoms): fraction not ok | 0.000 | 0.000 |  |
| V (type B atoms): max pyramid-vs-hull rel. error | 1.23e-15 | 1.15e-15 |  |
| V' (V' set atoms): protein atoms tessellated | 4235 | 4235 |  |
| V' (V' set atoms): cells ok | 4235 | 4235 |  |
| V' (V' set atoms): cells open | 0 | 0 |  |
| V' (V' set atoms): cells invalid_nucleus | 0 | 0 |  |
| V' (V' set atoms): cells degenerate | 0 | 0 |  |
| V' (V' set atoms): cells numerical | 0 | 0 |  |
| V' (V' set atoms): fraction not ok | 0.000 | 0.000 |  |
| V' (V' set atoms): max pyramid-vs-hull rel. error | 3.16e-08 | 1.04e-15 |  |

Unit tests (`scripts/test_voronoi.py`): see README. Open cells are never given a volume; 'invalid_nucleus' (radical rule, a plane distance <= 0) and 'numerical' (pyramid vs hull > 1e-6) cells are excluded and counted, not repaired.

## 2. Internal consistency of Vo

### Vo reference tables: diagnostics

Monomers: 364 (list `data/reference/vo_monomers.csv`); interior atom = zero accessible area in the monomer and an ok cell; first/last 2 residues, chain-break neighbours and residues with missing atoms dropped. Flag LOW_N: n < 100; unusable: n < 30.
Skipped entries (not used): 4p3r (IndexError: list index out of range)

#### bisector

- interior-candidate atoms (zero SASA, usable residue): 239417; cell status: ok 239417
- open or invalid: 0.00 % of candidates
- max pyramid-vs-hull relative error over all cells: 8.71e-08
- (residue, atom) entries: 167; usable (n >= 30): 167; LOW_N flagged: 2
- CV of interior volumes over usable entries: mean 0.0908, median 0.0889, max 0.1681; mean sd 1.6262 A^3
- split-half (200 random halves): mean |rel. diff| of Vo 0.00531, median 0.00385, 95th pct 0.01531
- resolution sensitivity (Vo from monomers with resolution <= cut vs all): <= 1.0 A (n=120): mean 0.00379, max 0.02988; <= 1.1 A (n=239): mean 0.00213, max 0.02001; <= 1.2 A (n=364): mean 0.00000, max 0.00000

#### radical

- interior-candidate atoms (zero SASA, usable residue): 239417; cell status: ok 239417
- open or invalid: 0.00 % of candidates
- max pyramid-vs-hull relative error over all cells: 9.68e-08
- (residue, atom) entries: 167; usable (n >= 30): 167; LOW_N flagged: 2
- CV of interior volumes over usable entries: mean 0.0861, median 0.0748, max 0.1705; mean sd 1.4643 A^3
- split-half (200 random halves): mean |rel. diff| of Vo 0.00502, median 0.00345, 95th pct 0.01510
- resolution sensitivity (Vo from monomers with resolution <= cut vs all): <= 1.0 A (n=120): mean 0.00349, max 0.02974; <= 1.1 A (n=239): mean 0.00193, max 0.02156; <= 1.2 A (n=364): mean 0.00000, max 0.00000



## 3. Agreement with paper Table 6

| metric | bisector | radical | note |
|---|---|---|---|
| V/Vo: n complexes | 72 | 72 |  |
| V/Vo: mean (mean of complexes) | 0.996 | 0.998 |  |
| V/Vo: sd (sample) | 0.030 | 0.027 |  |
| V/Vo: paper mean over the same matched rows | 1.012 | 1.012 |  |
| V/Vo: mean difference (ours - paper) | -0.016 | -0.014 |  |
| V/Vo: per-complex Pearson r with paper | 0.682 | 0.807 | matched rows |
| V'/Vo: n complexes | 36 | 36 |  |
| V'/Vo: mean (mean of complexes) | 0.987 | 1.008 |  |
| V'/Vo: sd (sample) | 0.023 | 0.023 |  |
| V'/Vo: paper mean over the same matched rows | 1.004 | 1.004 |  |
| V'/Vo: mean difference (ours - paper) | -0.019 | 0.003 |  |
| V'/Vo: per-complex Pearson r with paper | 0.773 | 0.913 | matched rows |
| %B: n complexes | 72 | 72 |  |
| %B: mean (mean of complexes) | 22.659 | 22.659 |  |
| %B: sd (sample) | 8.676 | 8.676 |  |
| %B: paper mean over the same matched rows | 26.333 | 26.333 |  |
| %B: mean difference (ours - paper) | -3.674 | -3.674 |  |
| %B: per-complex Pearson r with paper | 0.945 | 0.945 | matched rows |
| %B': n complexes | 36 | 36 |  |
| %B': mean (mean of complexes) | 49.689 | 49.689 |  |
| %B': sd (sample) | 15.483 | 15.483 |  |
| %B': paper mean over the same matched rows | 59.257 | 59.257 |  |
| %B': mean difference (ours - paper) | -8.720 | -8.720 |  |
| %B': per-complex Pearson r with paper | 0.970 | 0.970 | matched rows |
| V/Vo: Pearson r between the two rules (per complex) | 0.930 |  |  |

Paper (Table 6 / text): V/Vo mean 1.01 (s.d. 0.02 table, 0.06 text), %B 26.0; V'/Vo mean 1.0 (s.d. 0.02), %B' 59.0.

Group means (mean of per-complex values headline, pooled beside it, sample s.d.; paper mean/s.d. over the same matched rows). Complete table: `results/voronoi_group_stats.csv`.

| group | rule | quantity | n | ours mean | pooled | s.d. | paper mean (matched) | diff |
|---|---|---|---|---|---|---|---|---|
| protease-inhibitor | bisector | V/Vo | 19 | 0.979 | 0.980 | 0.015 | 0.997 | -0.018 |
| protease-inhibitor | bisector | V'/Vo | 16 | 0.980 | 0.979 | 0.014 | 0.998 | -0.018 |
| protease-inhibitor | radical | V/Vo | 19 | 0.980 | 0.981 | 0.013 | 0.997 | -0.017 |
| protease-inhibitor | radical | V'/Vo | 16 | 0.999 | 0.999 | 0.011 | 0.998 | 0.002 |
| large | bisector | V/Vo | 5 | 0.992 | 0.993 | 0.031 | 1.016 | -0.024 |
| large | bisector | V'/Vo | 3 | 0.975 | 0.977 | 0.006 | 0.997 | -0.021 |
| large | radical | V/Vo | 5 | 0.992 | 0.992 | 0.029 | 1.016 | -0.024 |
| large | radical | V'/Vo | 3 | 0.996 | 0.999 | 0.018 | 0.997 | -3.63e-04 |
| antibody-antigen | bisector | V/Vo | 17 | 0.994 | 0.992 | 0.029 | 1.021 | -0.027 |
| antibody-antigen | bisector | V'/Vo | 5 | 0.995 | 0.985 | 0.040 | 1.022 | -0.043 |
| antibody-antigen | radical | V/Vo | 17 | 1.004 | 1.002 | 0.026 | 1.021 | -0.017 |
| antibody-antigen | radical | V'/Vo | 5 | 1.026 | 1.019 | 0.026 | 1.022 | -0.007 |
| enzyme complexes | bisector | V/Vo | 8 | 1.020 | 1.011 | 0.031 | 1.020 | 1.60e-05 |
| enzyme complexes | bisector | V'/Vo | 4 | 1.008 | 0.997 | 0.032 | 1.030 | -0.022 |
| enzyme complexes | radical | V/Vo | 8 | 1.014 | 1.012 | 0.022 | 1.020 | -0.006 |
| enzyme complexes | radical | V'/Vo | 4 | 1.038 | 1.029 | 0.033 | 1.030 | 0.008 |
| G-proteins | bisector | V/Vo | 11 | 1.016 | 1.010 | 0.023 | 1.018 | -0.002 |
| G-proteins | bisector | V'/Vo | 6 | 0.995 | 0.994 | 0.013 | 1.007 | -0.011 |
| G-proteins | radical | V/Vo | 11 | 1.014 | 1.008 | 0.020 | 1.018 | -0.004 |
| G-proteins | radical | V'/Vo | 6 | 1.015 | 1.014 | 0.004 | 1.007 | 0.008 |
| misc | bisector | V/Vo | 12 | 0.992 | 0.999 | 0.036 | 1.009 | -0.017 |
| misc | bisector | V'/Vo | 2 | 0.972 | 0.976 | 0.021 | 0.970 | 0.002 |
| misc | radical | V/Vo | 12 | 0.992 | 0.999 | 0.038 | 1.009 | -0.017 |
| misc | radical | V'/Vo | 2 | 0.976 | 0.982 | 0.033 | 0.970 | 0.006 |
| all complexes | bisector | V/Vo | 72 | 0.996 | 0.994 | 0.030 | 1.012 | -0.016 |
| all complexes | bisector | V'/Vo | 36 | 0.987 | 0.985 | 0.023 | 1.004 | -0.019 |
| all complexes | radical | V/Vo | 72 | 0.998 | 0.996 | 0.027 | 1.012 | -0.014 |
| all complexes | radical | V'/Vo | 36 | 1.008 | 1.008 | 0.023 | 1.004 | 0.003 |

Mean %B and %B' by rule:

- bisector %B: mean 22.7, pooled 22.3, paper (matched) 26.3
- bisector %B': mean 49.7, pooled 49.3, paper (matched) 59.3
- radical %B: mean 22.7, pooled 22.3, paper (matched) 26.3
- radical %B': mean 49.7, pooled 49.3, paper (matched) 59.3
- bisector: complexes with %B' > 60 (shaded black in Figure 5b): 9 of 36 (paper: 17 of 36)
- radical: complexes with %B' > 60 (shaded black in Figure 5b): 9 of 36 (paper: 17 of 36)

## 4. Resolution-bias trend

| metric | bisector | radical | note |
|---|---|---|---|
| V/Vo: mean at paper Res <= 2.0 A (n) | 0.9866 (21) | 0.9893 (21) | paper 1.004 (22 structures) |
| V/Vo: mean at paper Res >= 2.5 A (n) | 1.0030 (36) | 1.0059 (36) | paper 1.016 (38 structures) |
| V/Vo: Pearson r with paper Res | 0.187 | 0.202 |  |
| V'/Vo: mean at paper Res <= 2.0 A (n) | 0.9796 (21) | 1.0056 (21) |  |
| V'/Vo: mean at paper Res >= 2.5 A (n) | nan (0) | nan (0) |  |
| V'/Vo: Pearson r with paper Res | 0.407 | 0.185 |  |

V'/Vo has no structures at Res >= 2.5 A by construction (water subset is Res <= 2.4 A), so the second V'/Vo resolution row is empty (nan).

Repo complexes with paper Res <= 2.0 A: 21 (paper 22 incl. gift complexes); >= 2.5 A: 36 (paper 38).

## Noisy ratios: few buried atoms

- bisector, fewest atoms entering V/Vo: 2pcc (n=8, V/Vo 1.060), 1mkw (n=10, V/Vo 0.957), 1a0o (n=13, V/Vo 1.008), 1nsn (n=18, V/Vo 0.984), 1nmb (n=18, V/Vo 1.040), 1jhl (n=22, V/Vo 1.033), 1gla (n=22, V/Vo 1.057), 1vfb (n=24, V/Vo 0.952)
- radical, fewest atoms entering V/Vo: 2pcc (n=8, V/Vo 1.027), 1mkw (n=10, V/Vo 0.955), 1a0o (n=13, V/Vo 1.012), 1nsn (n=18, V/Vo 1.001), 1nmb (n=18, V/Vo 1.051), 1jhl (n=22, V/Vo 1.029), 1gla (n=22, V/Vo 1.035), 1vfb (n=24, V/Vo 0.974)

## Excluded atoms

- bisector: type-B atoms 3440; entering V/Vo 3418; non-protein (ligand) 17; open 0; invalid nucleus 0; other cell failures 0; no usable Vo 5
- radical: type-B atoms 3440; entering V/Vo 3418; non-protein (ligand) 17; open 0; invalid nucleus 0; other cell failures 0; no usable Vo 5

## Caveats

- Phase 3 found a buried-atom fraction of 0.23 vs the paper's 0.35, so fewer/different atoms enter V/Vo than in the paper. Reported, not adjusted.
- Vo is built from monomers here, not from the unpublished Harpaz/Tsai tables, so a systematic offset in V/Vo is expected.
- Complexes with few buried atoms give noisy ratios; n is listed next to every ratio in `voronoi_per_complex.csv`.
- V'/Vo: 35 matched comparisons (the paper's 36 include *3, not in the PDB); waters take volume from cells in V' while Vo is built without waters (a bias toward smaller V' not corrected).
- Both rules share the Phase 2 radii; the radical rule's Vo uses the same radii.

## Recommendation

**Recommendation: the radical-plane rule**, with the caveat that the evidence for it is modest and comes mainly from tier 2; tiers 1 and 4 do not separate the rules.

1. **Geometric validity (tie).** Both rules pass tests 1-7 and give 100 % closed cells with zero open, invalid-nucleus, degenerate or numerical cells (3423 buried and 4235 V' atoms; 239,417 monomer interior atoms), and pyramid-vs-hull agreement is better than 1e-7 everywhere. The radical rule's possible failure (a plane distance <= 0) never occurred in this data, so validity does not distinguish them.
2. **Internal consistency of Vo (small edge to radical).** CV of the per-(residue, atom) interior volumes: mean 0.086 radical vs 0.091 bisector, median 0.075 vs 0.089; split-half difference of Vo 0.50 % vs 0.53 %; sensitivity to the monomer resolution cutoff 0.35 % vs 0.38 % at <= 1.0 A. All differences favour radical, but the split-half and resolution figures differ by only about 5-8 %. The radical rule also uses the same Phase 2 radii that define "buried" (zero accessible area), so the two definitions are consistent.
3. **Agreement with Table 6 (supports radical, not used alone).** Per-complex Pearson r with the paper is 0.81 vs 0.68 (V/Vo) and 0.91 vs 0.77 (V'/Vo); mean V'/Vo is 1.008 vs 1.004 (paper, same rows) for radical but 0.987 for bisector. V/Vo means are 0.998 and 0.996 against 1.012, and both rules sit about 0.015 below the paper (an offset expected from our own Vo). The s.d. of V/Vo (0.027 radical, 0.030 bisector) lies between the paper's 0.02 (table) and 0.06 (text). Mean %B and %B' are the same for both rules (22.7 and 49.7 vs 26 and 59) because they do not depend on the rule; they follow the lower buried-atom fraction found in Phase 3.
4. **Resolution trend (tie).** Both rules reproduce the sign of the paper's trend (mean V/Vo at <= 2.0 A 0.987 / 0.989 vs 1.003 / 1.006 at >= 2.5 A for bisector / radical; paper 1.004 and 1.016), with a similar difference (+0.016 / +0.017 vs the paper's +0.012), but both absolute levels are about 0.015 lower than the paper's. The correlation of V/Vo with resolution is weak (r 0.19 / 0.20).

If only tier 1 is applied the rules cannot be separated; the radical rule is preferred because its Vo is slightly more consistent and its results track the paper's per-complex pattern better, not because it matches the paper's mean.


