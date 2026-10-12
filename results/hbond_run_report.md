# HBPLUS interface hydrogen bonds: run report

Generated 2026-10-12T01:13:09+00:00

- HBPLUS executable: `/Users/jacobtenbosch/hbplus_build/hbplus`
- HBPLUS version: 3.2
- Criteria (defaults, unchanged): Minimum Angles; DHA 90.00, HAAA 90.00, DAAA 90.00 | Maximum Distances; D-A 3.9, H-A 2.5, S-S 3.0 | Maximum angles at aromatic acceptors DAAX 20.00, HAAAX 20.00 | Minimum covalent separation 3 Covalent bonds
- Hydrogens added by HBPLUS at Pauling positions; protein-protein bonds only; waters/HETATM removed before the run (1tco: FK506 contribution excluded).
- Complexes processed: 72 of 72. Not in PDB and skipped by design: *1, *2, *3 (gift complexes).


## Skipped / failed

None.


## Flags

- 1mkw: FAR_FROM_PAPER (mine 1, paper 14)


## Warnings

- 3tpi: modified residues treated as protein: ILE1016->ILE,VAL1017->VAL
- 1stf: modified residues treated as protein: CCS25->CYS
- 4htc: 1 bond(s) where HBPLUS M/S flag disagrees with atom-name rule
- 1dan: modified residues treated as protein: CGU14->GLU,CGU16->GLU,CGU19->GLU,CGU20->GLU,CGU25->GLU,CGU26->GLU,CGU29->GLU,CGU35->GLU,CGU6->GLU,CGU7->GLU
- 3hfl: modified residues treated as protein: PCA1->GLU
- 1dhk: modified residues treated as protein: PCA1->GLN
- 1ydr: modified residues treated as protein: TPO197->THR,SEP338->SER
- 1got: modified residues treated as protein: MSE104->MET,MSE106->MET,MSE115->MET,MSE119->MET,MSE194->MET,MSE236->MET,MSE239->MET,MSE243->MET,MSE308->MET,MSE319->MET,MSE49->MET,MSE84->MET
- 2trc: modified residues treated as protein: MSE101->MET,MSE164->MET,MSE68->MET,MSE72->MET,MSE98->MET
- 1atn: modified residues treated as protein: HIC73->HIS
- 2btf: modified residues treated as protein: HIC73->HIS


## Class means of Nhb (mine vs paper, the 72 complexes only)

| class | n | mine mean (sd) | reference-72 mean | paper mean (75) |
|---|---|---|---|---|
| protease-inhibitor | 19 | 8.79 (2.9) | 9.53 | 9.5 |
| large-protease | 5 | 15.20 (3.6) | 15.80 | 15.8 |
| antibody-antigen | 17 | 9.65 (3.2) | 8.94 | 8.5 |
| enzyme | 8 | 8.62 (4.6) | 8.62 | 8.9 |
| g-protein-signal | 11 | 13.64 (8.3) | 14.18 | 14.2 |
| miscellaneous | 12 | 8.25 (3.5) | 8.42 | 8.4 |
| all | 72 | 10.07 (4.9) | 10.25 | 10.1 |


## Spot checks from the paper's text

- 1cho: paper: peptide (main-chain) groups contribute more bonds than side chains; one charged bond. Mine: Nhb=10, MM/MS/SS=7/2/1, charged=1, salt bridges=0, bonds involving a side chain=3
- 1dvf: paper: side chains contribute most; six charged bonds, no salt bridge. Mine: Nhb=11, MM/MS/SS=2/4/5, charged=6, salt bridges=0, bonds involving a side chain=9
- 1got: paper: 18 bonds, all but one involve side chains; nine charged, five salt bridges. Mine: Nhb=18, MM/MS/SS=2/5/11, charged=9, salt bridges=4, bonds involving a side chain=16


## Tables 5A / 5B (pooled is the headline value; see hbond_table5.csv)

| table | category | paper | pooled | per-complex mean | basis |
|---|---|---|---|---|---|
| 5A | main-chain/main-chain | 0.24 | 0.247 | 0.266 | bonds |
| 5A | main-chain/side-chain | 0.4 | 0.399 | 0.392 | bonds |
| 5A | side-chain/side-chain | 0.36 | 0.354 | 0.342 | bonds |
| 5A | neutral | 0.7 | 0.532 | 0.554 | bonds |
| 5A | charged | 0.3 | 0.468 | 0.446 | bonds |
| 5A | salt bridge | 0.13 | 0.135 | 0.124 | bonds |
| 5B | main-chain N | 0.18 | 0.199 | 0.196 | distinct polar atoms |
| 5B | main-chain O | 0.26 | 0.259 | 0.272 | distinct polar atoms |
| 5B | side-chain N+ (Arg, Lys) | 0.17 | 0.159 | 0.159 | distinct polar atoms |
| 5B | side-chain O- (Asp, Glu) | 0.14 | 0.131 | 0.119 | distinct polar atoms |
| 5B | amide (Asn, Gln) | 0.09 | 0.092 | 0.097 | distinct polar atoms |
| 5B | OH (Ser, Thr, Tyr) | 0.13 | 0.131 | 0.13 | distinct polar atoms |
| 5B | others (His, Trp, Cys) | 0.03 | 0.029 | 0.027 | distinct polar atoms |
| 5B | unclassified (not in paper categories) |  | 0.0 | 0.0 | distinct polar atoms |
| 5B | main-chain N | 0.18 | 0.184 | 0.183 | bond slots (1 donor + 1 acceptor per bond) |
| 5B | main-chain O | 0.26 | 0.262 | 0.278 | bond slots (1 donor + 1 acceptor per bond) |
| 5B | side-chain N+ (Arg, Lys) | 0.17 | 0.168 | 0.165 | bond slots (1 donor + 1 acceptor per bond) |
| 5B | side-chain O- (Asp, Glu) | 0.14 | 0.134 | 0.12 | bond slots (1 donor + 1 acceptor per bond) |
| 5B | amide (Asn, Gln) | 0.09 | 0.088 | 0.095 | bond slots (1 donor + 1 acceptor per bond) |
| 5B | OH (Ser, Thr, Tyr) | 0.13 | 0.137 | 0.133 | bond slots (1 donor + 1 acceptor per bond) |
| 5B | others (His, Trp, Cys) | 0.03 | 0.028 | 0.026 | bond slots (1 donor + 1 acceptor per bond) |
| 5B | unclassified (not in paper categories) |  | 0.0 | 0.0 | bond slots (1 donor + 1 acceptor per bond) |


## HBPLUS usage output (no arguments)

```
HBPLUS Hydrogen Bond Calculator v 3.2            Oct 11 21:13:06 EDT 2026
(c) I McDonald, D Naylor, D Jones and J Thornton 1993 All Rights Reserved.

Configured for 100000 atoms and 24000 residues.

Criteria

Minimum Angles; DHA 90.00, HAAA 90.00, DAAA 90.00
Maximum Distances; D-A 3.9, H-A 2.5, S-S 3.0
Maximum angles at aromatic acceptors DAAX 20.00, HAAAX 20.00
Minimum covalent separation 3 Covalent bonds

Enter directory name for output file (default current directory)

Enter the name of the next file to be processed:
just a file name for a Brookhaven Format PDB file or
@file name for a file holding names of Brookhavenformat files - or a blank line to end.
```
