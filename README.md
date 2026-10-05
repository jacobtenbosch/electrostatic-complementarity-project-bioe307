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
│   ├── chain_mapping.csv   # template: which chains belong to which binding partner
│   └── components/         # (future) per-component split structures for ASA comparisons
├── logs/
│   ├── fetch_log.csv       # outcome of each download attempt
│   └── chain_inventory.txt # chain IDs/residue counts per structure, to aid chain_mapping.csv
├── scripts/
│   ├── fetch_structures.py # downloads all codes in data/pdb_codes.csv from RCSB
│   └── list_chains.py      # summarizes chains present in each downloaded structure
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

# Summarize chains per structure into logs/chain_inventory.txt
python scripts/list_chains.py
```

`./fetch-structures` is a wrapper that calls the venv's Python directly —
it works from a plain terminal with no `source venv/bin/activate` step and no
typing `python`. (It only exists for `fetch_structures.py`, the script run
most often with different inputs; `list_chains.py` still goes through the
venv the normal way.)

Both scripts are idempotent and skip files that already exist; pass `--force`
to re-download everything.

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
