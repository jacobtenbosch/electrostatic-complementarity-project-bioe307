# Vo reference tables: diagnostics

Monomers: 364 (list `data/reference/vo_monomers.csv`); interior atom = zero accessible area in the monomer and an ok cell; first/last 2 residues, chain-break neighbours and residues with missing atoms dropped. Flag LOW_N: n < 100; unusable: n < 30.
Skipped entries (not used): 4p3r (IndexError: list index out of range)

## bisector

- interior-candidate atoms (zero SASA, usable residue): 239417; cell status: ok 239417
- open or invalid: 0.00 % of candidates
- max pyramid-vs-hull relative error over all cells: 8.71e-08
- (residue, atom) entries: 167; usable (n >= 30): 167; LOW_N flagged: 2
- CV of interior volumes over usable entries: mean 0.0908, median 0.0889, max 0.1681; mean sd 1.6262 A^3
- split-half (200 random halves): mean |rel. diff| of Vo 0.00531, median 0.00385, 95th pct 0.01531
- resolution sensitivity (Vo from monomers with resolution <= cut vs all): <= 1.0 A (n=120): mean 0.00379, max 0.02988; <= 1.1 A (n=239): mean 0.00213, max 0.02001; <= 1.2 A (n=364): mean 0.00000, max 0.00000

## radical

- interior-candidate atoms (zero SASA, usable residue): 239417; cell status: ok 239417
- open or invalid: 0.00 % of candidates
- max pyramid-vs-hull relative error over all cells: 9.68e-08
- (residue, atom) entries: 167; usable (n >= 30): 167; LOW_N flagged: 2
- CV of interior volumes over usable entries: mean 0.0861, median 0.0748, max 0.1705; mean sd 1.4643 A^3
- split-half (200 random halves): mean |rel. diff| of Vo 0.00502, median 0.00345, 95th pct 0.01510
- resolution sensitivity (Vo from monomers with resolution <= cut vs all): <= 1.0 A (n=120): mean 0.00349, max 0.02974; <= 1.1 A (n=239): mean 0.00193, max 0.02156; <= 1.2 A (n=364): mean 0.00000, max 0.00000

