#!/usr/bin/env python3
"""Deterministic grammar-gate, xiesheng-gate, gloss-hygiene, OC/SVG, and polyphone linter for 《雅言自通》 v2."""
import argparse
import collections
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SRC_DIR = ROOT / "chapters" / "src"

LEX = json.loads((DATA / "master_lexicon.json").read_text(encoding="utf-8"))
ALL_LEX_OC = {v["oc"] for rec in LEX.values() for v in rec.get("variants", [])}
SYLLABUS = json.loads((DATA / "grammar_syllabus.json").read_text(encoding="utf-8"))
CH_MAP = {c["chapter"]: c for c in SYLLABUS["chapters"]}
BIRTHDAYS = SYLLABUS["particle_birthdays"]

CIRCULAR_GLOSS_RE = re.compile(r"（⚠️[^）]*(?:[離賣往來]也|^\s*於是、乃\s*$)[^）]*）")
GLOSS_RE = re.compile(r"（⚠️[^）]+）")
ANY_GLOSS_RE = re.compile(r"（[^）]*）")
MORPH_RE = re.compile(r"\[\[([^\]]+)\]\]")
IMG_RE = re.compile(r"^\s*!\[([^\]]*)\]\(([^)]+)\)\s*$", re.MULTILINE)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
MACRON_RE = re.compile(r"[āēīōū]|ə\u0304")
OC_VOWEL_RE = re.compile(r"[aeiouəāēīōū]")
ROC_TOK_RE = re.compile(r"[A-Za-zāēīōūə\u0304']+")

SECOND_SENSE_RE = re.compile(r"名詞|動詞|形容詞|介詞|副詞|讀 |又作|另義|別於|同前")
METALANG_STOP = set("讀對詞有作即為音尾字部等母稱呼如或與示加謂日之於以")
FUNC_PARTICLE_SKIP = set(
    "之而以於為則故然夫者所其此彼是無不非有也乎哉矣與亦"
    "人子母父君臣民王國城家日中大小上下多長好惡生來去出"
    "入行見言問曰坐立知聞過失得明正先後內外東西南北一二"
    "三四五六七八九十百千萬"
)

SEMANTIC_WATCHLIST = set(
    "近去為分度上下應譽解說女衣食見復數間從使當合和長語坐賈無夫王好惡治過折敗別行相藏種喪盛聽荷將傳難易遠重句"
)


def strip_for_grammar_scan(narrative_md: str) -> str:
    """Keep CJK and {oc} annotations, strip headings, images, （...） glosses, and [[...]] tags."""
    out_lines = []
    for ln in narrative_md.splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or re.fullmatch(r"!\[[^\]]*\]\([^)]+\)", s):
            continue
        if s.startswith("> "):
            s = s[2:]
        s = re.sub(r"（[^）]*）", "", s)
        s = re.sub(r"\[\[[^\]]*\]\]", "", s)
        out_lines.append(s)
    return "\n".join(out_lines)


def strip_for_pattern_count(text_with_oc: str) -> str:
    """Strip {oc} and ! markers while keeping CJK characters & punctuation."""
    return re.sub(r"\{[^}]*\}!?", "", text_with_oc)


def remove_exempts(text: str, exempt_patterns: list) -> str:
    cleaned = text
    for ep in exempt_patterns:
        cleaned = re.sub(ep, "＿" * 2, cleaned)
    return cleaned


def build_body_for_gloss_check(narrative_md: str) -> str:
    """Keep narrative body with （...） intact while stripping headings, images, {oc}, !, and [[...]]."""
    lines = []
    for ln in narrative_md.splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or re.fullmatch(r"!\[[^\]]*\]\([^)]+\)", s):
            continue
        if s.startswith("> "):
            s = s[2:]
        s = re.sub(r"\{[^}]*\}!?|\[\[[^\]]*\]\]", "", s)
        lines.append(s)
    return "\n".join(lines)


def check_first_occ_glosses(ch_num: int, narrative_md: str, ch_spec: dict, errors: list, warnings: list):
    body_clean = build_body_for_gloss_check(narrative_md)
    req_ffs = ch_spec.get("required_false_friends", [])

    # 1. Required false friends: must be glossed on FIRST occurrence
    for ff in req_ffs:
        in_g = 0
        hits = []
        i = 0
        while i < len(body_clean):
            if body_clean[i] == "（":
                in_g += 1
            elif body_clean[i] == "）" and in_g:
                in_g -= 1
            elif in_g == 0 and body_clean.startswith(ff, i):
                after = body_clean[i + len(ff) : i + len(ff) + 5]
                has_g = bool(re.match(r".{0,2}（⚠️", after))
                snip = body_clean[max(0, i - 4) : i + len(ff) + 8].replace("\n", " ")
                hits.append((has_g, snip))
            i += 1
        if hits and not hits[0][0] and any(h[0] for h in hits[1:]):
            errors.append(
                f"Ch{ch_num:02d} LATE_FALSE_FRIEND_GLOSS: '{ff}' first appears unglossed at 「{hits[0][1]}」"
            )

    # 2. Non-required 1-char glosses: warn if char appeared earlier unglossed as standalone (non-compound)
    req_set = set(req_ffs)
    in_g = 0
    seen_unglossed = {}
    i = 0
    while i < len(body_clean):
        ch = body_clean[i]
        if ch == "（":
            in_g += 1
            i += 1
            continue
        if ch == "）" and in_g:
            in_g -= 1
            i += 1
            continue
        if in_g == 0 and CJK_RE.match(ch):
            after = body_clean[i + 1 :]
            mg = re.match(r"（⚠️([^）]+)）", after)
            if mg:
                gloss_txt = mg.group(1)
                prev_c = body_clean[i - 1] if i > 0 else "。"
                rec_g = LEX.get(ch)
                is_poyin_g = bool(rec_g and rec_g.get("is_poyin"))
                is_compound_gloss = bool(CJK_RE.match(prev_c) and prev_c in gloss_txt)
                if (
                    ch not in req_set
                    and ch not in FUNC_PARTICLE_SKIP
                    and not is_poyin_g
                    and not is_compound_gloss
                    and not SECOND_SENSE_RE.search(gloss_txt)
                    and ch in seen_unglossed
                ):
                    warnings.append(
                        f"Ch{ch_num:02d} LATE_GLOSS: '{ch}' glossed as （⚠️{gloss_txt[:18]}） but appeared earlier at 「{seen_unglossed[ch]}」"
                    )
                i += 1 + len(mg.group(0))
                continue
            else:
                prev_c = body_clean[i - 1] if i > 0 else "。"
                next_c = body_clean[i + 1] if i + 1 < len(body_clean) else "。"
                if ch not in seen_unglossed and not (CJK_RE.match(prev_c) and CJK_RE.match(next_c)):
                    seen_unglossed[ch] = body_clean[max(0, i - 3) : i + 5].replace("\n", " ")
        i += 1


def check_appendix_oc_and_xiesheng(ch_num: int, appendix_md: str, nar_plain: str, ch_spec: dict, errors: list):
    # 1. GFM table checks: 甲/乙類 classification & single-char OC verification
    in_xs = False
    for ln in appendix_md.splitlines():
        s = ln.strip()
        if re.match(r"^###\s*.*諧聲族", s):
            in_xs = True
            continue
        if in_xs and s.startswith("#"):
            in_xs = False
        if not s.startswith("|") or re.match(r"^\s*\|[\s:\-|]+\|\s*$", s):
            continue
        cols = [c.strip() for c in s.strip("|").split("|")]
        if len(cols) >= 2:
            # 甲類 / 乙類 check
            if "甲類" in cols[0] and "乙類" not in cols[0]:
                for c in cols[1:]:
                    for m in re.finditer(r"`([A-Za-zāēīōūə\u0304']+)`", c):
                        oc = m.group(1)
                        if len(oc) >= 2 and OC_VOWEL_RE.search(oc) and not MACRON_RE.search(oc):
                            errors.append(
                                f"Ch{ch_num:02d} APPENDIX_TYPE_AB_MISMATCH: expected 甲類 (macron) in 「{cols[0]}」 but got '{oc}'"
                            )
            elif "乙類" in cols[0] and "甲類" not in cols[0]:
                for c in cols[1:]:
                    for m in re.finditer(r"`([A-Za-zāēīōūə\u0304']+)`", c):
                        oc = m.group(1)
                        if len(oc) >= 2 and OC_VOWEL_RE.search(oc) and MACRON_RE.search(oc):
                            errors.append(
                                f"Ch{ch_num:02d} APPENDIX_TYPE_AB_MISMATCH: expected 乙類 (no macron) in 「{cols[0]}」 but got '{oc}'"
                            )
            # Single-char col i followed by pure backtick OC cell col i+1
            for idx in range(len(cols) - 1):
                if re.fullmatch(r"[\u4e00-\u9fff]", cols[idx]) and cols[idx] in LEX:
                    nxt = cols[idx + 1].strip()
                    if CJK_RE.search(nxt) or "`" not in nxt:
                        continue
                    ch = cols[idx]
                    valid = {v["oc"] for v in LEX[ch]["variants"]}
                    for bm in re.finditer(r"`([^`]+)`", nxt):
                        for part in re.split(r"[／/]", bm.group(1)):
                            oc = part.strip()
                            if (
                                len(oc) >= 2
                                and re.fullmatch(r"[A-Za-zāēīōūə\u0304']+", oc)
                                and OC_VOWEL_RE.search(oc)
                                and oc not in valid
                            ):
                                errors.append(
                                    f"Ch{ch_num:02d} APPENDIX_OC_MISMATCH: table '{ch}' `{oc}` not in {sorted(valid)}"
                                )
        # 諧聲族 attestation check
        if in_xs and ch_spec.get("allow_xiesheng", True) and len(cols) >= 3:
            if re.fullmatch(r"[\u4e00-\u9fff]", cols[1]) and cols[1] not in nar_plain:
                errors.append(
                    f"Ch{ch_num:02d} XIESHENG_UNATTESTED: '{cols[1]}' listed in 諧聲族 table but absent from narrative"
                )

    # 2. Inline char + backtick OC citations
    for m in re.finditer(r"([\u4e00-\u9fff])\s*`([A-Za-zāēīōūə\u0304']+)`", appendix_md):
        ch, oc = m.group(1), m.group(2)
        if ch in METALANG_STOP or ch not in LEX:
            continue
        if len(oc) >= 2 and OC_VOWEL_RE.search(oc):
            valid = {v["oc"] for v in LEX[ch]["variants"]}
            if oc not in valid:
                errors.append(
                    f"Ch{ch_num:02d} APPENDIX_OC_MISMATCH: inline '{ch}' `{oc}` not in {sorted(valid)}"
                )


def check_svgs(ch_num: int, narrative_md: str, ch_spec: dict, errors: list):
    img_matches = IMG_RE.findall(narrative_md)
    referenced = [src for _, src in img_matches]
    expected_svg = ch_spec.get("svg")
    if expected_svg and expected_svg not in referenced:
        errors.append(f"Ch{ch_num:02d} SVG_MISSING: expected '{expected_svg}' in narrative")
    for src in referenced:
        svg_path = ROOT / src
        if not svg_path.exists():
            errors.append(f"Ch{ch_num:02d} SVG_FILE_MISSING: {src}")
            continue
        try:
            root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
        except ET.ParseError as e:
            errors.append(f"Ch{ch_num:02d} SVG_PARSE_ERROR ({src}): {e}")
            continue
        for el in root.iter():
            tag = el.tag.split("}")[-1]
            if tag not in {"text", "title"}:
                continue
            txt = "".join(el.itertext())
            if tag == "text" and not ch_spec.get("allow_xiesheng", True) and "←" in txt:
                errors.append(f"Ch{ch_num:02d} SVG_XIESHENG_ARROW ({src}): '{txt.strip()}'")
            for ch in set(CJK_RE.findall(txt)):
                if ch not in LEX:
                    errors.append(f"Ch{ch_num:02d} SVG_UNKNOWN_CHAR ({src}): '{ch}'")
            if tag == "text" and el.attrib.get("class", "").startswith("oc"):
                for tok in ROC_TOK_RE.findall(txt):
                    if len(tok) >= 2 and tok not in ALL_LEX_OC:
                        errors.append(f"Ch{ch_num:02d} SVG_INVALID_OC ({src}): '{tok}'")


def print_semantic_report(ch_num: int, narrative_md: str):
    nar_with_oc = strip_for_grammar_scan(narrative_md)
    nar_plain = strip_for_pattern_count(nar_with_oc)

    # 1. 弗 clauses
    fu_lines = []
    for idx, ln in enumerate(nar_plain.splitlines(), 1):
        if "弗" in ln:
            fu_lines.append((idx, ln.strip()))
    print(f"  [Semantic: 弗 clauses] Ch{ch_num:02d} ({len(fu_lines)} line(s)):")
    for idx, ln in fu_lines:
        print(f"    L{idx}: {ln}")

    # 2. Contextual polyphones watchlist
    hits = []
    for ln_idx, ln in enumerate(narrative_md.splitlines(), 1):
        s = ln.strip()
        if not s or s.startswith("#") or re.fullmatch(r"!\[[^\]]*\]\([^)]+\)", s):
            continue
        in_gloss = 0
        in_tag = 0
        i = 0
        while i < len(ln):
            if ln[i] == "（":
                in_gloss += 1
            elif ln[i] == "）" and in_gloss:
                in_gloss -= 1
            elif ln.startswith("[[", i):
                in_tag += 1
                i += 1
            elif ln.startswith("]]", i) and in_tag:
                in_tag -= 1
                i += 1
            elif not in_gloss and not in_tag and ln[i] in SEMANTIC_WATCHLIST:
                ch = ln[i]
                ov = None
                if i + 1 < len(ln) and ln[i + 1] == "{":
                    end = ln.find("}", i + 2)
                    if end != -1:
                        ov = ln[i + 2 : end].strip().rstrip("^") or None
                rec = LEX.get(ch)
                if rec:
                    chosen = ov if ov else rec["default_oc"]
                    tag_str = f"{{{ov}}}" if ov else f"[default: {chosen}]"
                    note = ""
                    for v in rec["variants"]:
                        if v["oc"] == chosen and v.get("note"):
                            note = v["note"]
                            break
                    prefix = "[CHECK: default=krō 彎曲, phrase=kros] " if (ch == "句" and ov is None) else ""
                    ctx = re.sub(r"\{[^}]*\}!?|\[\[[^\]]*\]\]|（⚠️[^）]*）", "", ln[max(0, i - 4) : i + 5])
                    hits.append((ln_idx, ch, tag_str, ctx, f"{prefix}{note}".strip()))
            i += 1
    if hits:
        print(f"  [Semantic: Contextual Polyphones] Ch{ch_num:02d} ({len(hits)} occurrence(s)):")
        for ln_idx, ch, tag_str, ctx, note in hits:
            note_part = f" | {note}" if note else ""
            print(f"    L{ln_idx:02d} {ch} {tag_str} 「{ctx}」{note_part}")


def audit_chapter(
    ch_num: int,
    verbose_polyphones: bool = False,
    narrative_only: bool = False,
    semantic: bool = False,
) -> tuple:
    src_path = SRC_DIR / f"ch{ch_num:02d}.md"
    if not src_path.exists():
        return [f"Missing {src_path}"], [], {}

    raw = src_path.read_text(encoding="utf-8")
    parts = re.split(r"\n---\s*\n", raw, maxsplit=1)
    if len(parts) != 2:
        if narrative_only:
            narrative_md, appendix_md = raw, ""
        else:
            return [f"Ch{ch_num:02d}: Missing '---' separator"], [], {}
    else:
        narrative_md, appendix_md = parts
        if narrative_only:
            appendix_md = ""

    ch_spec = CH_MAP.get(ch_num)
    if not ch_spec:
        return [f"Ch{ch_num:02d}: Not defined in data/grammar_syllabus.json"], [], {}

    errors = []
    warnings = []

    nar_with_oc = strip_for_grammar_scan(narrative_md)
    nar_plain = strip_for_pattern_count(nar_with_oc)

    # 1. Zero premature particles / constructions
    for rule in BIRTHDAYS:
        if ch_num >= rule["birthday"]:
            continue
        pat = rule["pattern"]
        scan_target = nar_with_oc if ("\\{" in pat or "{" in pat) else nar_plain
        scan_target = remove_exempts(scan_target, rule.get("exempt_patterns", []))
        hits = list(re.finditer(pat, scan_target))
        if hits:
            snips = []
            for m in hits[:4]:
                a = max(0, m.start() - 6)
                b = min(len(scan_target), m.end() + 6)
                snips.append(scan_target[a:b].replace("\n", " "))
            errors.append(
                f"Ch{ch_num:02d} PREMATURE '{rule['label']}' (birthday=Ch{rule['birthday']}, count={len(hits)}): "
                + " | ".join(f"「{x}」" for x in snips)
            )

    # Ch. 2 special check: only possessive 之 allowed (no object 之 before punctuation / 於 / 以)
    if ch_num == 2:
        obj_hits = list(re.finditer(r"之(?=[。！？，；：」』於以])", nar_plain))
        if obj_hits:
            snips = [nar_plain[max(0, m.start() - 6) : m.end() + 4].replace("\n", " ") for m in obj_hits[:4]]
            errors.append(
                f"Ch02 PREMATURE object '之' (birthday=Ch03, count={len(obj_hits)}): "
                + " | ".join(f"「{x}」" for x in snips)
            )

    # 2. Birthday repetition floors
    for req in ch_spec.get("required_patterns", []):
        target = nar_with_oc if ("\\{" in req["regex"] or "{" in req["regex"]) else nar_plain
        cnt = len(re.findall(req["regex"], target))
        if cnt < req["min_count"]:
            errors.append(
                f"Ch{ch_num:02d} LOW REPETITION '{req['label']}': got {cnt}, need >= {req['min_count']}"
            )

    # 3. Quote balance & leaked {oc} braces & hard 弗 guard
    if narrative_md.count("「") != narrative_md.count("」"):
        errors.append(
            f"Ch{ch_num:02d} QUOTE_IMBALANCE: 「={narrative_md.count('「')} vs 」={narrative_md.count('」')}"
        )
    if narrative_md.count("『") != narrative_md.count("』"):
        errors.append(
            f"Ch{ch_num:02d} QUOTE_IMBALANCE: 『={narrative_md.count('『')} vs 』={narrative_md.count('』')}"
        )
    for gm in ANY_GLOSS_RE.finditer(narrative_md):
        if re.search(r"\{[^}]+\}", gm.group(0)):
            errors.append(f"Ch{ch_num:02d} GLOSS_BRACE_LEAK: {gm.group(0)}")
    if not narrative_only:
        for bm in re.finditer(r"[\u4e00-\u9fff]\{[A-Za-zāēīōūə\u0304']+\}", appendix_md):
            errors.append(f"Ch{ch_num:02d} APPENDIX_BRACE_LEAK: {bm.group(0)}")

    for fm in re.finditer(r"弗敢[\u4e00-\u9fff]{2,}|弗(?:出|入|至|往|歸)[\u4e00-\u9fff]", nar_plain):
        errors.append(f"Ch{ch_num:02d} FU_EXPLICIT_OBJ: 「{fm.group(0)}」 (弗=不＋之 forbids explicit object/place)")

    # 4. Zero xiesheng in Ch. 1–10
    if not ch_spec.get("allow_xiesheng", True):
        for mm in MORPH_RE.finditer(narrative_md):
            if "←" in mm.group(1):
                errors.append(f"Ch{ch_num:02d} XIESHENG_ARROW banned before Ch11: [[{mm.group(1)}]]")
        if not narrative_only and re.search(r"諧聲族|從.{1,2}得聲|從.{1,2}聲", appendix_md):
            errors.append(f"Ch{ch_num:02d} XIESHENG_APPENDIX banned before Ch11 (found 諧聲族 / 得聲 / 從X聲)")

    # 5. Circular glosses & duplicate ⚠️ glosses & required false friends & first-occ check
    gloss_counts = collections.Counter()
    for ln in narrative_md.splitlines():
        if ln.strip().startswith("#"):
            continue
        for gm in GLOSS_RE.finditer(ln):
            g = gm.group(0)
            gloss_counts[g] += 1
            if CIRCULAR_GLOSS_RE.search(g) or re.fullmatch(r"（⚠️\s*於是、乃\s*）", g):
                errors.append(f"Ch{ch_num:02d} CIRCULAR_GLOSS: {g}")
    for g, cnt in gloss_counts.items():
        if cnt > 1:
            warnings.append(f"Ch{ch_num:02d} DUPLICATE_GLOSS ({cnt}x): {g}")

    for ff in ch_spec.get("required_false_friends", []):
        if re.search(rf"{re.escape(ff)}(?:\{{[^}}]*\}}!?)?(?:\[\[[^\]]*\]\])?（⚠️", narrative_md):
            continue
        if re.search(rf"{re.escape(ff)}.{{0,2}}（⚠️", re.sub(r"\{[^}]*\}!?|\[\[[^\]]*\]\]", "", narrative_md)):
            continue
        errors.append(f"Ch{ch_num:02d} MISSING_FALSE_FRIEND_GLOSS: '{ff}' lacks an inline （⚠️ ...） cue")

    check_first_occ_glosses(ch_num, narrative_md, ch_spec, errors, warnings)

    # 6. Polyphone safety audit
    non_poyin_multi = collections.defaultdict(list)
    for ln_idx, ln in enumerate(narrative_md.splitlines(), 1):
        s = ln.strip()
        if not s or s.startswith("#") or re.fullmatch(r"!\[[^\]]*\]\([^)]+\)", s):
            continue
        in_gloss = 0
        in_tag = 0
        i = 0
        while i < len(ln):
            if ln[i] == "（":
                in_gloss += 1
            elif ln[i] == "）" and in_gloss:
                in_gloss -= 1
            elif ln.startswith("[[", i):
                in_tag += 1
                i += 1
            elif ln.startswith("]]", i) and in_tag:
                in_tag -= 1
                i += 1
            elif not in_gloss and not in_tag and CJK_RE.match(ln[i]):
                ch = ln[i]
                ov = None
                if i + 1 < len(ln) and ln[i + 1] == "{":
                    end = ln.find("}", i + 2)
                    if end != -1:
                        ov = ln[i + 2 : end].strip().rstrip("^") or None
                rec = LEX.get(ch)
                if rec:
                    valid_ocs = {v["oc"] for v in rec["variants"]}
                    if rec["is_poyin"]:
                        if ov is None:
                            errors.append(f"Ch{ch_num:02d}:L{ln_idx} POYIN_MISSING_TAG '{ch}' (allowed: {sorted(valid_ocs)})")
                        elif ov not in valid_ocs:
                            errors.append(f"Ch{ch_num:02d}:L{ln_idx} POYIN_INVALID '{ch}{{{ov}}}' (allowed: {sorted(valid_ocs)})")
                    elif len(valid_ocs) > 1 and ov is None:
                        ctx = re.sub(r"\{[^}]*\}!?|\[\[[^\]]*\]\]|（⚠️[^）]*）", "", ln[max(0, i - 4) : i + 5])
                        non_poyin_multi[ch].append((ln_idx, rec["default_oc"], ctx))
            i += 1

    # 7. SVG lint
    check_svgs(ch_num, narrative_md, ch_spec, errors)

    # 8. Appendix checks (skipped in --narrative-only)
    if not narrative_only:
        for req_sec in ["《虛詞與句式》", "《習題》", "習題甲", "習題乙", "習題丙"]:
            if req_sec not in appendix_md:
                errors.append(f"Ch{ch_num:02d} MISSING_SECTION '{req_sec}'")
        if "《音韻與形態》" not in appendix_md and "《音韻要點》" not in appendix_md:
            errors.append(f"Ch{ch_num:02d} MISSING_SECTION '《音韻與形態》' or '《音韻要點》'")

        check_appendix_oc_and_xiesheng(ch_num, appendix_md, nar_plain, ch_spec, errors)

        ex_idx = appendix_md.find("《習題》")
        if ex_idx != -1:
            ex_text = appendix_md[ex_idx:]
            for cm in re.finditer(r"抑或|安在|幾許|何謂", ex_text):
                errors.append(f"Ch{ch_num:02d} EXERCISE_CRYPTIC_PROMPT: '{cm.group(0)}'")

    if verbose_polyphones and non_poyin_multi:
        print(f"  [Polyphone Audit] Ch{ch_num:02d} non-poyin multi-variant chars ({len(non_poyin_multi)}):")
        for ch in sorted(non_poyin_multi):
            oc = non_poyin_multi[ch][0][1]
            cnt = len(non_poyin_multi[ch])
            samp = " / ".join(f"L{ln}「{ctx}」" for ln, _, ctx in non_poyin_multi[ch][:2])
            print(f"    {ch} ({oc}, {cnt}x): {samp}")

    if semantic:
        print_semantic_report(ch_num, narrative_md)

    stats = {
        "gloss_count": sum(gloss_counts.values()),
        "non_poyin_multi_chars": len(non_poyin_multi),
    }
    return errors, warnings, stats


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("target", nargs="?", help="Chapter path e.g. chapters/src/ch01.md")
    parser.add_argument("--all", action="store_true", help="Audit all existing chapters")
    parser.add_argument("--max-ch", type=int, default=None, help="Audit chapters 1..N")
    parser.add_argument("--polyphones", action="store_true", help="Print non-poyin multi-variant audit")
    parser.add_argument("--narrative-only", action="store_true", help="Audit narrative only (skip appendix checks)")
    parser.add_argument("--semantic", action="store_true", help="Print 弗 clauses and contextual polyphone review table")
    args = parser.parse_args()

    if args.max_ch is not None:
        ch_nums = list(range(1, args.max_ch + 1))
    elif args.all or args.target == "--all":
        ch_nums = sorted(int(m.group(1)) for p in SRC_DIR.glob("ch*.md") if (m := re.fullmatch(r"ch(\d{2})\.md", p.name)))
    elif args.target:
        m = re.search(r"ch(\d{2})\.md$", args.target)
        if not m:
            print(f"Unrecognized target: {args.target}", file=sys.stderr)
            sys.exit(2)
        ch_nums = [int(m.group(1))]
    else:
        parser.error("Provide a chapter file path, --max-ch N, or --all")

    total_errors = 0
    for n in ch_nums:
        errs, warns, stats = audit_chapter(
            n,
            verbose_polyphones=args.polyphones,
            narrative_only=args.narrative_only,
            semantic=args.semantic,
        )
        status = "PASS" if not errs else "FAIL"
        g_cnt = stats.get("gloss_count", 0)
        mp = stats.get("non_poyin_multi_chars", 0)
        print(f"AUDIT CH {n:02d} [{status}] | errors={len(errs)} warnings={len(warns)} ⚠️={g_cnt} multi_var={mp}")
        for w in warns:
            print(f"  WARN: {w}")
        for e in errs:
            print(f"  ERR:  {e}")
        total_errors += len(errs)

    sys.exit(1 if total_errors else 0)


if __name__ == "__main__":
    main()
