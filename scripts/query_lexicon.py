#!/usr/bin/env python3
"""Query canonical Reader's Old Chinese readings for one or more Traditional characters."""
import json
import sys
from pathlib import Path

LEX = json.loads((Path(__file__).resolve().parent.parent / "data" / "master_lexicon.json").read_text(encoding="utf-8"))

def main():
    if len(sys.argv) < 2:
        print("用法：python3 scripts/query_lexicon.py <漢字字串>")
        sys.exit(1)
    text = "".join(sys.argv[1:])
    seen = set()
    for ch in text:
        if ch in seen or ch.isspace() or not ("\u4e00" <= ch <= "\u9fff"):
            continue
        seen.add(ch)
        rec = LEX.get(ch)
        if not rec:
            print(f"{ch}\tMISSING")
            continue
        tag = "[POYIN 必標{oc}]" if rec["is_poyin"] else "[單讀]"
        vars_str = " | ".join(
            f"{v['oc']} ({v['bs']}{' — ' + v['note'] if v['note'] else ''})"
            for v in rec["variants"]
        )
        print(f"{ch}\t{tag}\t預設: {rec['default_oc']}\t變體: {vars_str}")

if __name__ == "__main__":
    main()
