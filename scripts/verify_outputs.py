#!/usr/bin/env python3
"""End-to-end verification suite for 《雅言自通》 Vol. 1 Ch. 1-14 & Ch. 8-14 deliverables."""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COPY_DIR = (
    Path(os.environ["YAYAN_COPY_DIR"])
    if os.environ.get("YAYAN_COPY_DIR")
    else (Path("/home/antigravity") if ROOT.parent == Path("/home/antigravity") else None)
)
COMPILED = ROOT / "chapters" / "compiled"
REVIEW_01_07 = ROOT / "reviews" / "lesson_reviews_ch01_07.md"
REVIEW_08_14 = ROOT / "reviews" / "lesson_reviews_ch08_14.md"

EDITIONS = [
    ("yayan_zitong_vol1_ch1-7", range(1, 8)),
    ("yayan_zitong_vol1_ch1-14", range(1, 15)),
    ("yayan_zitong_vol1_ch8-14", range(8, 15)),
]

sys.path.insert(0, str(ROOT / "scripts"))
from validate_chapter import SIMPLIFIED_BAN, is_likely_roc_token, CJK_RE, ASCII_WORD_RE  # noqa: E402
from build_lexicon import bs2014_to_readers_oc  # noqa: E402


def strip_markup_for_plain(nar_md: str) -> str:
    txt = re.sub(r"<rt>[^<]*</rt>", "", nar_md)
    txt = re.sub(r"<[^>]+>", "", txt)
    txt = re.sub(r"（[^）]*）", "", txt)
    txt = re.sub(r"`\[[^\]]*\]`", "", txt)
    txt = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", txt)
    return txt


def check_zero_english(md_path: Path, epub_path: Path, label: str) -> list:
    hits = []
    md_text = md_path.read_text(encoding="utf-8")
    md_stripped = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", md_text)
    md_stripped = re.sub(r"<rt>[^<]*</rt>", "", md_stripped)
    md_stripped = re.sub(r"<[^>]+>", "", md_stripped)
    md_stripped = re.sub(r"\*[A-Za-zŋəɢʔʰʷˤ\u0325\u030A\[\]()<>.,\-~|/]+", " ", md_stripped)
    for cm in re.finditer(r"`([^`\n]+)`", md_stripped):
        inner = re.sub(r"\*[A-Za-zŋəɢʔʰʷˤ\u0325\u030A\[\]()<>.,\-~|/]+", " ", cm.group(1))
        for m in ASCII_WORD_RE.finditer(inner):
            tok = m.group(0)
            if len(tok) >= 2 and not is_likely_roc_token(tok, allow_lex_oc=True):
                hits.append((f"{label}:MD-code", tok))
    md_nocode = re.sub(r"`[^`\n]+`", " ", md_stripped)
    for ln in md_nocode.splitlines():
        in_table = ln.strip().startswith("|")
        for m in ASCII_WORD_RE.finditer(ln):
            tok = m.group(0)
            if len(tok) >= 2 and not is_likely_roc_token(tok, allow_lex_oc=in_table):
                hits.append((f"{label}:MD", tok))

    with zipfile.ZipFile(epub_path, "r") as zf:
        for name in zf.namelist():
            if name.endswith(".xhtml"):
                root = ET.fromstring(zf.read(name).decode("utf-8"))

                def scan_elem(elem, in_phonetic=False):
                    tag = elem.tag.split("}")[-1]
                    if tag in {"rt", "style", "script"}:
                        return
                    now_phon = in_phonetic or tag in {"code", "td", "th"}
                    if elem.text:
                        txt = re.sub(r"\*[A-Za-zŋəɢʔʰʷˤ\u0325\u030A\[\]()<>.,\-~|/]+", " ", elem.text)
                        for m in ASCII_WORD_RE.finditer(txt):
                            tok = m.group(0)
                            if len(tok) >= 2 and not is_likely_roc_token(tok, allow_lex_oc=now_phon):
                                hits.append((f"{label}:{name}", tok))
                    for child in elem:
                        scan_elem(child, now_phon)
                        if child.tail:
                            tail = re.sub(r"\*[A-Za-zŋəɢʔʰʷˤ\u0325\u030A\[\]()<>.,\-~|/]+", " ", child.tail)
                            for m in ASCII_WORD_RE.finditer(tail):
                                tok = m.group(0)
                                if len(tok) >= 2 and not is_likely_roc_token(tok, allow_lex_oc=in_phonetic):
                                    hits.append((f"{label}:{name}", tok))

                scan_elem(root)
            elif name.endswith(".svg"):
                root = ET.fromstring(zf.read(name).decode("utf-8"))
                for el in root.iter():
                    if el.tag.endswith("text") and el.text:
                        for m in ASCII_WORD_RE.finditer(el.text):
                            tok = m.group(0)
                            if len(tok) >= 2 and not is_likely_roc_token(tok, allow_lex_oc=True):
                                hits.append((f"{label}:{name}", tok))
    return hits


def check_epub_container(epub_path: Path, label: str, expected_ch_range) -> tuple:
    errs = []
    raw_bytes = epub_path.read_bytes()
    if raw_bytes[30:38] != b"mimetype" or raw_bytes[38:58] != b"application/epub+zip":
        errs.append(f"{label}: Raw header bytes mismatch: {raw_bytes[30:58]!r}")
    with zipfile.ZipFile(epub_path, "r") as zf:
        names = zf.namelist()
        if names[0] != "mimetype":
            errs.append(f"{label}: First ZIP entry is {names[0]}, not mimetype")
        zi0 = zf.getinfo("mimetype")
        if zi0.compress_type != zipfile.ZIP_STORED:
            errs.append(f"{label}: mimetype compress_type={zi0.compress_type}")
        name_set = set(names)
        for n in expected_ch_range:
            if f"OEBPS/ch{n:02d}.xhtml" not in name_set:
                errs.append(f"{label}: Missing OEBPS/ch{n:02d}.xhtml")
        for name in names:
            if name.endswith((".xml", ".opf", ".ncx", ".xhtml", ".svg")):
                try:
                    root = ET.fromstring(zf.read(name))
                except ET.ParseError as e:
                    errs.append(f"{label}: XML parse error in {name}: {e}")
                    continue
                if name.endswith(".opf"):
                    base = Path(name).parent
                    for el in root.iter():
                        if el.tag.endswith("item"):
                            href = el.attrib.get("href", "")
                            target = str((base / href).as_posix())
                            if target not in name_set:
                                errs.append(f"{label}: OPF broken href: {target}")
                if name.endswith(".xhtml"):
                    base = Path(name).parent
                    for el in root.iter():
                        for attr in ("href", "src"):
                            val = el.attrib.get(attr, "")
                            if val and not val.startswith(("#", "http")):
                                target = str((base / val).as_posix())
                                if target not in name_set:
                                    errs.append(f"{label}: {name} broken {attr}: {target}")
        return errs, len(names)


def main():
    failures = []

    # 1. LEXICON_CHECK
    lex = json.loads((ROOT / "data" / "master_lexicon.json").read_text(encoding="utf-8"))
    tsv_lines = (ROOT / "data" / "raw_baxtersagart.tsv").read_text(encoding="utf-8").splitlines()[1:]
    bs_bad = 0
    for l in tsv_lines:
        cols = l.split("\t")
        if len(cols) >= 5 and cols[4].strip():
            try:
                bs2014_to_readers_oc(cols[4])
            except Exception:
                bs_bad += 1
    missing_ch_chars = []
    for n in range(1, 15):
        ch = json.loads((COMPILED / f"ch{n:02d}.json").read_text(encoding="utf-8"))
        nar_plain = strip_markup_for_plain(ch["narrative_md"])
        for c in set(CJK_RE.findall(nar_plain + ch["appendix_md"])):
            if c not in lex:
                missing_ch_chars.append((n, c))
    if bs_bad == 0 and not missing_ch_chars:
        print(f"LEXICON_CHECK: PASS ({len(tsv_lines)} BS2014 rows valid, {len(lex)} lexicon chars, 0 missing across Ch. 1-14)")
    else:
        print(f"LEXICON_CHECK: FAIL (bs_bad={bs_bad}, missing={missing_ch_chars[:15]})")
        failures.append("LEXICON_CHECK")

    # 2. ZERO_ENGLISH_CHECK (both editions: MD, EPUB XHTMLs, EPUB SVG text)
    eng_hits = []
    for stem, _ in EDITIONS:
        eng_hits.extend(check_zero_english(ROOT / f"{stem}.md", ROOT / f"{stem}.epub", stem))
    if not eng_hits:
        print("ZERO_ENGLISH_CHECK: PASS (0 English words in ch1-14 & ch8-14 MD/XHTML/SVG)")
    else:
        print(f"ZERO_ENGLISH_CHECK: FAIL ({len(eng_hits)} hits: {eng_hits[:20]})")
        failures.append("ZERO_ENGLISH_CHECK")

    # 3. TRADITIONAL_SCRIPT_CHECK
    simp_hits = set()
    for stem, _ in EDITIONS:
        md_text = (ROOT / f"{stem}.md").read_text(encoding="utf-8")
        for c in re.sub(r"!\[[^\]]*\]\([^)]+\)", "", md_text):
            if c in SIMPLIFIED_BAN:
                simp_hits.add(c)
        with zipfile.ZipFile(ROOT / f"{stem}.epub", "r") as zf:
            for name in zf.namelist():
                if name.endswith((".xhtml", ".svg")):
                    txt = zf.read(name).decode("utf-8")
                    for c in txt:
                        if c in SIMPLIFIED_BAN:
                            simp_hits.add(c)
    if not simp_hits:
        print("TRADITIONAL_SCRIPT_CHECK: PASS (0 Simplified-only characters across both editions)")
    else:
        print(f"TRADITIONAL_SCRIPT_CHECK: FAIL ({''.join(sorted(simp_hits))})")
        failures.append("TRADITIONAL_SCRIPT_CHECK")

    # 4. SYLLABUS_METRICS_CHECK (Ch. 1-14)
    syl_errs = []
    markers = {
        2: ["陶盆", "犯禁"],
        9: ["桃之夭夭", "灼灼其華", "有蕡其實", "其葉蓁蓁"],
        12: ["碩鼠碩鼠", "無食我黍", "無食我麥", "無食我苗"],
        13: ["鄭人有且置履者", "木蘭之櫝", "曾子之妻之市", "棘刺之端為母猴"],
        14: ["七術", "董閼于", "棄灰", "吹竽", "三石", "九石"],
    }
    for n in range(1, 15):
        ch = json.loads((COMPILED / f"ch{n:02d}.json").read_text(encoding="utf-8"))
        if not (680 <= ch["narrative_chars"] <= 960):
            syl_errs.append(f"Ch{n} chars={ch['narrative_chars']}")
        if ch["warn_gloss_count"] < 6:
            syl_errs.append(f"Ch{n} ⚠️={ch['warn_gloss_count']}")
        if ch["morph_tag_count"] < 6:
            syl_errs.append(f"Ch{n} []={ch['morph_tag_count']}")
        if n <= 6 and ch["ruby_pct"] != 100.0:
            syl_errs.append(f"Ch{n} ruby={ch['ruby_pct']}%")
        if 7 <= n <= 12 and not (12.0 <= ch["ruby_pct"] <= 55.0):
            syl_errs.append(f"Ch{n} tier2 ruby={ch['ruby_pct']}% (expected 12-55%)")
        if n >= 13 and not (5.0 <= ch["ruby_pct"] <= 28.0):
            syl_errs.append(f"Ch{n} tier3 ruby={ch['ruby_pct']}% (expected 5-28%)")
        if n in markers:
            plain_all = strip_markup_for_plain(ch["narrative_md"])
            for mk in markers[n]:
                if mk not in plain_all:
                    syl_errs.append(f"Ch{n} missing key phrase '{mk}'")
        for req in ["《音韻與形態》", "《習題》", "習題甲", "習題乙", "習題丙"]:
            if req not in ch["appendix_md"]:
                syl_errs.append(f"Ch{n} missing {req}")
    if not syl_errs:
        print("SYLLABUS_METRICS_CHECK: PASS (all 14 chapters meet length, gloss, tag, 3-tier taper, canon text, and exercise specs)")
    else:
        print(f"SYLLABUS_METRICS_CHECK: FAIL ({syl_errs})")
        failures.append("SYLLABUS_METRICS_CHECK")

    # 5. EPUB_CONTAINER_CHECK (both editions + root copies)
    epub_errs = []
    entry_counts = []
    for stem, ch_range in EDITIONS:
        errs, cnt = check_epub_container(ROOT / f"{stem}.epub", stem, ch_range)
        epub_errs.extend(errs)
        entry_counts.append(f"{stem}={cnt}")
        if COPY_DIR:
            for ext in (".md", ".epub"):
                src = ROOT / f"{stem}{ext}"
                dst = COPY_DIR / f"{stem}{ext}"
                if not dst.exists() or dst.stat().st_size != src.stat().st_size:
                    epub_errs.append(f"Copy mismatch for {dst}")
    if not epub_errs:
        print(f"EPUB_CONTAINER_CHECK: PASS ({', '.join(entry_counts)} entries, uncompressed mimetype, 0 XML/link/copy errors)")
    else:
        print(f"EPUB_CONTAINER_CHECK: FAIL ({epub_errs})")
        failures.append("EPUB_CONTAINER_CHECK")

    # 6. REVIEWER_SIGN_OFF (both Turn 1 Ch. 1-7 and Turn 2 Ch. 8-14)
    r1_ok = REVIEW_01_07.exists() and "FINAL_STATUS: ALL_7_LESSONS_APPROVED" in REVIEW_01_07.read_text(encoding="utf-8")
    r2_ok = REVIEW_08_14.exists() and "FINAL_STATUS: ALL_7_LESSONS_CH08_14_APPROVED" in REVIEW_08_14.read_text(encoding="utf-8")
    if r1_ok and r2_ok:
        print("REVIEWER_SIGN_OFF: PASS (ALL_7_LESSONS_APPROVED + ALL_7_LESSONS_CH08_14_APPROVED)")
    else:
        print(f"REVIEWER_SIGN_OFF: FAIL (ch01-07={r1_ok}, ch08-14={r2_ok})")
        failures.append("REVIEWER_SIGN_OFF")

    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
