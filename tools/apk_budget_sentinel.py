#!/usr/bin/env python3
import argparse, os, sys
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apk", required=True, help="Path to APK")
    ap.add_argument("--budget-kb", type=int, required=True, help="Max size in KB")
    args = ap.parse_args()

    p = Path(args.apk)
    if not p.exists():
        print(f"APK not found: {p}", file=sys.stderr)
        sys.exit(2)

    size_kb = p.stat().st_size // 1024
    if size_kb > args.budget_kb:
        print(f"APK size {size_kb}KB exceeds budget {args.budget_kb}KB", file=sys.stderr)
        sys.exit(1)
    print(f"OK: APK size {size_kb}KB within budget {args.budget_kb}KB")

if __name__ == "__main__":
    main()