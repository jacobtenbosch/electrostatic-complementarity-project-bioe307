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
- [ ] Phase 2 — Interface area (ASA) via FreeSASA
- [ ] Phase 3 — Atom classification (contact/buried/peripheral) and packing density
- [ ] Phase 4 — Chemical/amino-acid composition of interfaces
- [ ] Phase 5 — Hydrogen bonds and interface water molecules

## Repository structure

```
ppi-interfaces/
├── data/
│   ├── pdb_codes.csv       # the 72 PDB codes from Table 1, with description/category
│   ├── raw_pdb/            # downloaded structures (one .pdb per code)
│   ├── chain_assignments.csv # reviewed, hand-edited chain -> component split (input to Phase 2)
│   └── components/         # (future) per-component split structures for ASA comparisons
├── logs/
│   └── fetch_log.csv       # outcome of each download attempt
├── scripts/
│   ├── fetch_structures.py # downloads all codes in data/pdb_codes.csv from RCSB
│   └── assign_chains.py    # drafts data/chain_assignments.csv from COMPND headers (run on request only)
├── fetch-structures        # wrapper: runs fetch_structures.py via the venv, no activation needed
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
