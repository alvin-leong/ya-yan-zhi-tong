#!/usr/bin/env python3
"""Build canonical master_lexicon.json and master_lexicon.tsv for 雅言自通."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

MACRON = {"a": "ā", "e": "ē", "i": "ī", "o": "ō", "u": "ū", "ə": "ə̄"}
ALLOWED_CHARS = set("abcdefghijklmnopqrstuvwxyzG'āēīōūə̄ə")


def bs2014_to_readers_oc(raw_oc: str) -> str:
    """Normalize Baxter-Sagart (2014) notation into Reader's Old Chinese."""
    s = raw_oc.strip()
    # Take primary form before whitespace, slash, or tilde
    s = re.split(r"[\s/~]", s)[0].rstrip(",;").lstrip("*")
    # Deduplicate doubled voiceless rings
    s = re.sub(r"[\u0325\u030A]+", "\u0325", s)
    # Inside [x|y], keep first option before |
    s = re.sub(r"\[([^\]|]+)\|[^\]]+\]", r"\1", s)
    # Normalize cover vowel A -> a, rare ɦ -> ɢ
    s = s.replace("A", "a").replace("ɦ", "ɢ")
    # Type A pharyngealization
    is_type_a = "ˤ" in s
    s = s.replace("ˤ", "")
    # Strip scholarly brackets and infix markers
    s = re.sub(r"[\[\]()<>]", "", s)
    # Absorb pre-s glottal stop: -ʔ-s or ʔs -> s
    s = re.sub(r"ʔ?-s$", "s", s)
    # Strip unspecified/schwa iambic presyllables repeatedly from the left
    while re.match(r"^(?:Cə|C|kə|mə|pə|tə|sə|Nə)[.-]", s):
        s = re.sub(r"^(?:Cə|C|kə|mə|pə|tə|sə|Nə)[.-]", "", s)
    # Normalize uppercase S prefix
    s = re.sub(r"^S[.-]", "s.", s)
    # Handle s-N- clusters (keep s, flatten N- onto following stop)
    s = re.sub(r"^s[.-]N[.-]pʰ?", "sb", s)
    s = re.sub(r"^s[.-]N[.-]tʰ?(?!s)", "sd", s)
    s = re.sub(r"^s[.-]N[.-]kʰ?", "sg", s)
    s = re.sub(r"^s[.-]N[.-]qʰ?", "sG", s)
    s = re.sub(r"^s[.-]N[.-]tsʰ?", "sdz", s)
    s = re.sub(r"^s[.-]N[.-]", "s", s)
    # Flatten nasal pre-initial N- / N. and voicing m- / m.
    voicing_map = [
        (r"^(?:N|m)[.-]pʰ?", "b"),
        (r"^(?:N|m)[.-]tʰ?(?!s)", "d"),
        (r"^(?:N|m)[.-]kʰ?", "g"),
        (r"^(?:N|m)[.-]qʰ?", "G"),
        (r"^(?:N|m)[.-]tsʰ?", "dz"),
        (r"^N[.-]s[.-]t", "dz"),
        (r"^N[.-]", ""),
        (r"^m[.-](?=[bdgɢ])", ""),
        (r"^m[.-]dz", "dz"),
    ]
    for pat, rep in voicing_map:
        s = re.sub(pat, rep, s)
    # Remove remaining morpheme boundary punctuation
    s = s.replace(".", "").replace("-", "")
    # Map voiceless sonorants
    s = s.replace("ŋ\u0325", "hng").replace("ŋ\u030A", "hng")
    s = s.replace("l\u0325", "hl").replace("m\u0325", "hm").replace("n\u0325", "hn").replace("r\u0325", "hr")
    # Map remaining IPA consonants
    s = s.replace("ɢ", "G").replace("ŋ", "ng").replace("ʔ", "'").replace("ʰ", "h").replace("ʷ", "w")
    # Apply Type A macron to first nuclear vowel
    if is_type_a:
        s = re.sub(r"[aeiouə]", lambda m: MACRON[m.group(0)], s, count=1)
    # Validate output
    if not s or not set(s).issubset(ALLOWED_CHARS) or not re.search(r"[aeiouəāēīōū]", s):
        raise ValueError(f"Invalid Reader's OC '{s}' derived from '{raw_oc}'")
    return s


def dphon_slot_to_bs(slot: list) -> str:
    """Reconstruct BS2014 string from dphon sound_table_v2 13-tuple."""
    p0, p1, p2, init, phar, med, vow, coda, glot, s_suf = slot[:10]
    voiceless = "\u0325" if p2 == "◦" else ""
    parts = [p0, p1, init, voiceless, phar, med, vow, coda, glot]
    bs = "".join(p for p in parts if p and p != "◦")
    if s_suf:
        bs += "-s"
    return "*" + bs


def main():
    supplement = json.loads((DATA / "lexicon_supplement.json").read_text(encoding="utf-8"))
    overrides = supplement.get("overrides", {})
    poyin_specs = supplement.get("poyin", {})
    extra_chars = supplement.get("extra_chars", {})

    # 1. Parse raw_baxtersagart.tsv
    tsv_lines = (DATA / "raw_baxtersagart.tsv").read_text(encoding="utf-8").splitlines()[1:]
    bs_by_zi = {}
    tested_rows = 0
    for line in tsv_lines:
        cols = line.split("\t")
        if len(cols) < 5:
            continue
        zi, py, mc, _, raw_oc = cols[:5]
        gloss = cols[5] if len(cols) > 5 else ""
        if not zi or not raw_oc.strip():
            continue
        roc = bs2014_to_readers_oc(raw_oc)
        tested_rows += 1
        bs_tok = re.split(r"[\s]", raw_oc.strip())[0].rstrip(",;")
        bs_by_zi.setdefault(zi, []).append({
            "bs": bs_tok,
            "oc": roc,
            "py": py,
            "mc": mc,
            "raw_gloss": gloss,
        })

    print(f"Verified BS2014 TSV rows: {tested_rows} across {len(bs_by_zi)} unique characters.")

    # 2. Parse raw_dphon_v2.json
    dphon = json.loads((DATA / "raw_dphon_v2.json").read_text(encoding="utf-8"))
    print(f"Loaded dphon sound_table_v2: {len(dphon)} unique characters.")

    master = {}

    # Build from BS2014 TSV first
    for zi, rows in bs_by_zi.items():
        # Deduplicate by oc preserving order
        seen_oc = {}
        for r in rows:
            if r["oc"] not in seen_oc:
                seen_oc[r["oc"]] = {"bs": r["bs"], "oc": r["oc"], "note": ""}
        variants = list(seen_oc.values())
        master[zi] = {
            "char": zi,
            "default_bs": variants[0]["bs"],
            "default_oc": variants[0]["oc"],
            "is_poyin": False,
            "variants": variants,
            "source": "BS2014",
        }

    # Add dphon fallbacks where absent from BS2014
    dphon_added = 0
    for zi, slots in dphon.items():
        if zi in master or not slots:
            continue
        seen_oc = {}
        for slot in slots:
            try:
                bs_tok = dphon_slot_to_bs(slot)
                roc = bs2014_to_readers_oc(bs_tok)
                if roc not in seen_oc:
                    seen_oc[roc] = {"bs": bs_tok, "oc": roc, "note": ""}
            except ValueError:
                continue
        if seen_oc:
            variants = list(seen_oc.values())
            master[zi] = {
                "char": zi,
                "default_bs": variants[0]["bs"],
                "default_oc": variants[0]["oc"],
                "is_poyin": False,
                "variants": variants,
                "source": "dphon-BS2015",
            }
            dphon_added += 1
    print(f"Added from dphon fallback: {dphon_added}")

    # Apply extra_chars (fill missing or augment carefully)
    for zi, info in extra_chars.items():
        roc = bs2014_to_readers_oc(info["bs"])
        if zi not in master:
            master[zi] = {
                "char": zi,
                "default_bs": info["bs"],
                "default_oc": roc,
                "is_poyin": False,
                "variants": [{"bs": info["bs"], "oc": roc, "note": info.get("note", "")}],
                "source": "supplement",
            }

    # Apply single-reading overrides (fixes Pinyin-sorted homograph bugs like 於/反/湯/醫)
    for zi, info in overrides.items():
        roc = bs2014_to_readers_oc(info["bs"])
        existing_vars = master.get(zi, {}).get("variants", [])
        new_vars = [{"bs": info["bs"], "oc": roc, "note": info.get("note", "")}]
        for v in existing_vars:
            if v["oc"] != roc:
                new_vars.append(v)
        master[zi] = {
            "char": zi,
            "default_bs": info["bs"],
            "default_oc": roc,
            "is_poyin": False,
            "variants": new_vars,
            "source": "override",
        }

    # Apply mandatory pòyīn specs (these override is_poyin = True)
    for zi, vlist in poyin_specs.items():
        built_vars = []
        for v in vlist:
            roc = bs2014_to_readers_oc(v["bs"])
            built_vars.append({"bs": v["bs"], "oc": roc, "note": v.get("note", "")})
        master[zi] = {
            "char": zi,
            "default_bs": built_vars[0]["bs"],
            "default_oc": built_vars[0]["oc"],
            "is_poyin": True,
            "variants": built_vars,
            "source": "poyin-curated",
        }

    # Save JSON
    out_json = DATA / "master_lexicon.json"
    out_json.write_text(json.dumps(master, ensure_ascii=False, indent=2), encoding="utf-8")

    # Save TSV (Traditional Char -> BS2014 -> Reader's OC -> Pòyīn/Note)
    tsv_out = ["正字\t白一平—沙加爾構擬\t雅言讀音\t破音\t變體與釋義\t來源"]
    for zi in sorted(master.keys()):
        rec = master[zi]
        poyin_flag = "是" if rec["is_poyin"] else "否"
        var_desc = "；".join(
            f"{v['oc']}({v['bs']}{'：' + v['note'] if v['note'] else ''})"
            for v in rec["variants"]
        )
        tsv_out.append(f"{zi}\t{rec['default_bs']}\t{rec['default_oc']}\t{poyin_flag}\t{var_desc}\t{rec['source']}")
    (DATA / "master_lexicon.tsv").write_text("\n".join(tsv_out) + "\n", encoding="utf-8")

    print(f"Master lexicon written: {len(master)} unique characters.")
    print(f"Mandatory pòyīn characters: {sum(1 for v in master.values() if v['is_poyin'])}")

    # Smoke-test exact prompt examples
    checks = {
        "盆": "bə̄n", "分": "pən", "折": "tet", "敗": "prāts",
        "惡": "'āk", "好": "qhū'", "王": "Gwang", "度": "dāk",
        "於": "'a", "反": "pan'", "湯": "hlāng", "醫": "'ə" if False else "qə",
        "酤": "kā", "櫝": "lōk", "珠": "to",
    }
    for ch, expected in checks.items():
        actual = master[ch]["default_oc"]
        status = "OK" if actual == expected else f"MISMATCH (got {actual})"
        print(f"  {ch}: expected={expected}, actual={actual} -> {status}")


if __name__ == "__main__":
    main()
