#!/usr/bin/env python3
"""Phase 7 orchestrator: Tables 1-6 (CSV + Markdown + PNG in results/tables/), this work vs the paper.

Usage: python scripts/make_tables.py [--only table1 ... table6]
"""
import argparse
import sys

import tables_p7 as t


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    names = ["table1", "table2", "table3", "table4", "table5", "table6"]
    ap.add_argument("--only", nargs="*", default=names)
    a = ap.parse_args()
    for k in a.only:
        out = getattr(t, k)()
        print(f"[{k}]", out if not isinstance(out, tuple) else out[-1] if k == "table2" else out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
