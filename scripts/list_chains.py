#!/usr/bin/env python3
"""Summarize the chains present in each downloaded PDB file.

This is a planning aid for the (future, not-yet-implemented) chain-splitting
step: it reports, per structure, which chain IDs exist, how many protein
residues and hetero groups (waters/ligands) they contain, and any COMPND
header lines describing the molecules. This makes it possible to hand-curate
data/chain_mapping.csv (which chains belong to which of the two binding
partners) without having to open each structure individually.

Usage:
    python scripts/list_chains.py [--pdbdir PATH] [--out PATH]
"""
import argparse
from collections import OrderedDict
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
DEFAULT_PDBDIR = PROJECT_ROOT / "data" / "raw_pdb"
DEFAULT_OUT = PROJECT_ROOT / "logs" / "chain_inventory.txt"


def summarize_structure(path: Path) -> str:
    protein_chains: "OrderedDict[str, dict]" = OrderedDict()
    hetero_chains: "OrderedDict[str, dict]" = OrderedDict()
    compnd_lines = []

    with path.open(encoding="utf-8", errors="replace") as f:
        for line in f:
            record = line[0:6]

            if record == "COMPND":
                compnd_lines.append(line[10:].strip())
                continue

            if record not in ("ATOM  ", "HETATM"):
                continue
            if len(line) < 27:
                continue

            chain_id = line[21] if line[21] != " " else "_"
            res_name = line[17:20].strip()
            res_seq = line[22:26].strip()
            i_code = line[26].strip()
            res_key = (res_name, res_seq, i_code)

            bucket = protein_chains if record == "ATOM  " else hetero_chains
            entry = bucket.setdefault(chain_id, {"residues": set(), "res_names": {}})
            entry["residues"].add(res_key)
            entry["res_names"][res_name] = entry["res_names"].get(res_name, 0) + 1

    lines = [f"=== {path.stem} ==="]

    if compnd_lines:
        lines.append("COMPND: " + " ".join(compnd_lines))

    if protein_chains:
        for chain_id, info in protein_chains.items():
            n_res = len(info["residues"])
            seqs = sorted(int(s) for (_, s, _) in info["residues"] if s.lstrip("-").isdigit())
            span = f"{seqs[0]}-{seqs[-1]}" if seqs else "n/a"
            lines.append(f"  Chain {chain_id}: {n_res} protein residues (ATOM), resSeq {span}")
    else:
        lines.append("  (no ATOM records found)")

    if hetero_chains:
        het_summaries = []
        for chain_id, info in hetero_chains.items():
            names = ", ".join(f"{name}x{count}" for name, count in sorted(info["res_names"].items()))
            het_summaries.append(f"{chain_id}: {names}")
        lines.append("  HETATM by chain: " + "; ".join(het_summaries))

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdbdir", type=Path, default=DEFAULT_PDBDIR)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()

    pdb_files = sorted(args.pdbdir.glob("*.pdb"))
    if not pdb_files:
        print(f"No .pdb files found in {args.pdbdir}. Run fetch_structures.py first.")
        return 1

    args.out.parent.mkdir(parents=True, exist_ok=True)

    blocks = [summarize_structure(p) for p in pdb_files]
    args.out.write_text("\n\n".join(blocks) + "\n", encoding="utf-8")

    print(f"Summarized {len(pdb_files)} structures -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
