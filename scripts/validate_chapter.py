#!/usr/bin/env python3
"""Validate and compile 雅言自通 chapter authoring DSL into rubied Markdown and XHTML."""
import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SRC_DIR = ROOT / "chapters" / "src"
OUT_DIR = ROOT / "chapters" / "compiled"
OUT_DIR.mkdir(parents=True, exist_ok=True)

LEX = json.loads((DATA / "master_lexicon.json").read_text(encoding="utf-8"))

# Strictly Simplified-only characters (carefully excluding valid Traditional homographs like 後/后, 隻/只, 余, 云, 姜, 寧/宁, 尸, 咸, 台, 叶, 号)
SIMPLIFIED_BAN = set(
    "国车买卖见败郑韩赵魏齐燕书长门问闻说语论赏罚实椟还岁农时器医应负专东业丝两严丧个临为举义乌乐习乡乱争亚产亲亿仅从仓仪们价众优会伟传伤伦伪体佣侠侣侧侨俭债倾偿儿党兰关兴养兽内册写军农冲决况冻净凉减几凤凭凯击刘则刚创删划剧劝办务动励劲劳势勋区华协单卖卢卤卫却厂厅历厉压厌厕厢厦厨县参双发变叙叠叹听启吴员咏响哑唤啸喷团园围国图圆圣场块坚坛坝坞坟坠垄垒垦垫堕墙壮声壳壶处备复够头夺奋奖奥妆妇妈妪姗娄娅娆娇娱娴婴婵婶嫔孙学孪宝实宠审宪宫宽宾寝对寻导寿将尔尘尝尧尽层届属屡岁岂岗岛岭岳峡峦峰峻崭驱验骑骗驴驶驹驻驼驾骂骄骆骇骋骏"
    "马鸟鱼龙凤龟齿齐龄龙庞龟"
)
# Double-check valid Traditional chars aren't accidentally in SIMPLIFIED_BAN
SIMPLIFIED_BAN -= set("別余云台叶号咸姜宁尸山器燕魏")

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
ASCII_WORD_RE = re.compile(r"[A-Za-zāēīōūə̄ə']+")

# Known Reader's OC syllable checker (allows Reader's OC tokens, e.g. prāts, qhū', Gwrēn, hlāng, etc.)
ROC_CHARS = set("abcdefghijklmnopqrstuvwxyzG'āēīōūə̄ə")
ROC_ALLOWED_WORDS = {
    "a", "e", "i", "o", "u", "ə", "ā", "ē", "ī", "ō", "ū", "ə̄",
    "p", "t", "k", "q", "b", "d", "g", "G", "ph", "th", "kh", "qh",
    "ts", "tsh", "dz", "s", "h", "hl", "hm", "hn", "hr", "hng", "ng", "l", "m", "n", "r", "w", "j",
    "kr", "pr", "tr", "sr", "mr", "br", "dr", "gr", "dr", "kw", "gw", "qw", "Gw", "qwh", "gwr",
    "ptk", "rnj",
}


ALL_LEX_OC = {
    v["oc"] for rec in LEX.values() for v in rec.get("variants", [])
}
ALL_LEX_OC_LOWER = {oc.lower() for oc in ALL_LEX_OC}


def is_likely_roc_token(tok: str, allow_lex_oc: bool = False) -> bool:
    """Return True if tok looks like a Reader's OC syllable or phonological symbol, not an English word."""
    t_raw = tok.strip(".,;:!?()[]{}~/-—–·→←＋+*\"「」『』《》〈〉")
    if allow_lex_oc and t_raw and t_raw.lower() in ALL_LEX_OC_LOWER:
        return True
    t = t_raw.strip("'")
    if not t:
        return True
    # Must contain only ROC chars
    if not set(t).issubset(ROC_CHARS):
        return False
    if t in ROC_ALLOWED_WORDS:
        return True
    if allow_lex_oc and t.lower() in ALL_LEX_OC_LOWER:
        return True
    # Known English stopwords that should NEVER appear in book prose/tags
    english_ban = {
        "the", "and", "for", "with", "from", "this", "that", "verb", "noun", "adj", "adv",
        "intr", "tr", "type", "old", "chinese", "chapter", "note", "gloss", "see", "like",
        "means", "mean", "not", "yes", "who", "what", "when", "where", "why", "how",
        "caus", "put", "exo", "nom", "perf", "prog", "subj", "obj", "part", "prep",
        "pron", "conj", "neg", "mod", "pos", "poyin", "pinyin", "tone", "rhyme",
        "cluster", "series", "root", "form", "read", "aloud", "answer", "question",
        "exercise", "table", "summary", "image", "figure", "fig", "svg", "md", "epub",
        "han", "feizi", "shijing", "orberg", "familia", "romana", "pensa", "pensum",
        "king", "love", "hate", "buy", "sell", "dog", "wine", "pearl", "box", "shoe",
        "pot", "bowl", "spear", "shield", "rabbit", "hare", "plow", "stump", "sick",
        "ill", "soup", "water", "good", "bad", "run", "walk", "sit", "eat", "drink",
        "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
        "vs", "cf", "eg", "ie", "etc", "lit", "fig", "alt", "var", "std", "new",
    }
    if t.lower() in english_ban:
        return False
    # If it contains macron, schwa, apostrophe, or G, it's definitely OC notation
    if any(ch in t for ch in "āēīōūə̄ə'G"):
        return True
    # Valid OC syllables are short (<= 6 chars) with specific syllable structure
    if len(t) <= 6 and re.match(r"^(?:s|h|p|t|k|q|b|d|g|m|n|l|r|w|j|ts|dz|ng)*[aeiou]+(?:ng|p|t|k|r|n|m|j|w|s)*$", t):
        # Reject suspicious common English short words
        if t.lower() in {
            "is", "in", "it", "to", "of", "on", "at", "by", "or", "as", "an", "be", "we", "he",
            "me", "my", "no", "so", "do", "go", "up", "us", "if", "am", "was", "are", "but",
            "can", "had", "has", "her", "his", "him", "its", "let", "may", "now", "our", "out",
            "own", "say", "she", "too", "use", "way", "you", "all", "any", "ask", "big", "bit",
            "cut", "day", "did", "end", "far", "few", "get", "got", "hot", "job", "law", "lot",
            "low", "man", "men", "old", "pay", "put", "red", "run", "sat", "set", "sit", "son",
            "tax", "top", "try", "war", "win", "yet", "note", "name", "page", "part", "read",
            "rule", "same", "show", "side", "size", "step", "stop", "sure", "take", "tall",
            "tell", "term", "test", "text", "than", "them", "then", "they", "thin", "time",
            "turn", "unit", "used", "very", "view", "want", "well", "went", "were", "west",
            "will", "word", "work", "year", "your", "zero", "also", "back", "been", "both",
            "call", "came", "case", "city", "come", "copy", "dark", "data", "deep", "does",
            "done", "down", "each", "east", "easy", "else", "even", "ever", "fact", "fall",
            "fast", "feel", "file", "fill", "find", "fine", "five", "flow", "food", "foot",
            "four", "free", "full", "gave", "give", "goes", "gone", "good", "grow", "half",
            "hand", "hard", "have", "head", "hear", "held", "help", "here", "high", "hold",
            "home", "hope", "hour", "hurt", "idea", "into", "just", "keep", "kept", "kind",
            "knew", "know", "land", "last", "late", "lead", "left", "less", "life", "line",
            "list", "live", "long", "look", "lost", "loud", "made", "main", "make", "many",
            "mark", "mean", "meet", "mind", "miss", "more", "most", "move", "much", "must",
            "near", "need", "next", "nice", "none", "open", "over", "pair", "pass", "past",
            "path", "pick", "plan", "play", "plus", "poor", "pull", "pure", "push", "real",
            "rest", "rich", "ride", "ring", "rise", "road", "role", "room", "safe", "said",
            "save", "seed", "seem", "seen", "self", "send", "sent", "shop", "sign", "slow",
            "soft", "soil", "sold", "some", "song", "soon", "sort", "spot", "star", "stay",
            "such", "suit", "sun", "talk", "team", "that", "them", "this", "till", "told",
            "tone", "took", "town", "tree", "true", "type", "upon", "wait", "walk", "wall",
            "warm", "week", "wide", "wife", "wild", "wish", "wood", "word", "yard",
        }:
            return False
        return True
    return False


def parse_narrative_tokens(paragraph: str):
    """
    Tokenize a narrative paragraph into structured items:
      ("img", alt, src)
      ("gloss", text)          # （...）
      ("morph", text)          # [[...]]
      ("han", ch, explicit_oc, force_ruby)
      ("punct", text)
    """
    # Check standalone image line
    m_img = re.fullmatch(r"\s*!\[([^\]]*)\]\(([^)]+)\)\s*", paragraph)
    if m_img:
        return [("img", m_img.group(1), m_img.group(2))]

    tokens = []
    i = 0
    n = len(paragraph)
    while i < n:
        ch = paragraph[i]
        # Inline gloss （...）
        if ch == "（":
            j = paragraph.find("）", i + 1)
            if j == -1:
                raise ValueError(f"Unclosed （ in: {paragraph[i:i+40]}")
            tokens.append(("gloss", paragraph[i : j + 1]))
            i = j + 1
            continue
        # Inline morph tag [[...]]
        if paragraph.startswith("[[", i):
            j = paragraph.find("]]", i + 2)
            if j == -1:
                raise ValueError(f"Unclosed [[ in: {paragraph[i:i+40]}")
            tokens.append(("morph", paragraph[i + 2 : j]))
            i = j + 2
            continue
        # CJK char possibly followed by {oc} or {^} or {oc}!
        if CJK_RE.match(ch):
            explicit_oc = None
            force_ruby = False
            i += 1
            if i < n and paragraph[i] == "{":
                j = paragraph.find("}", i + 1)
                if j == -1:
                    raise ValueError(f"Unclosed {{ in: {paragraph[i-1:i+30]}")
                spec = paragraph[i + 1 : j].strip()
                i = j + 1
                if spec == "^":
                    force_ruby = True
                elif spec.endswith("^"):
                    explicit_oc = spec[:-1].strip()
                    force_ruby = True
                else:
                    explicit_oc = spec
                if i < n and paragraph[i] == "!":
                    force_ruby = True
                    i += 1
            # Also force ruby if immediately followed by [[...]]
            if paragraph.startswith("[[", i):
                force_ruby = True
            tokens.append(("han", ch, explicit_oc, force_ruby))
            continue
        # Non-han text/punctuation
        tokens.append(("punct", ch))
        i += 1
    return tokens


def check_zero_english_text(text: str, context: str, allow_oc_tokens: bool = True, allow_lex_oc: bool = False, errors: list = None):
    # Strip markdown image links
    cleaned = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", text)
    # Strip BS2014 starred citations in appendix tables (e.g., *C.qˤoŋ, *[d]ˤak-s)
    cleaned = re.sub(r"\*[A-Za-zŋəɢʔʰʷˤ\u0325\u030A\[\]()<>.,\-~|/]+", "", cleaned)
    # Check inline code spans separately with allow_lex_oc=True (never cross newlines)
    for cm in re.finditer(r"`([^`\n]+)`", cleaned):
        inner = cm.group(1)
        inner = re.sub(r"\*[A-Za-zŋəɢʔʰʷˤ\u0325\u030A\[\]()<>.,\-~|/]+", " ", inner)
        for m in ASCII_WORD_RE.finditer(inner):
            tok = m.group(0)
            if len(tok) >= 2 and not is_likely_roc_token(tok, allow_lex_oc=True):
                errors.append(f"Suspected English word '{tok}' in {context} (code): {inner[:60]}")
    cleaned = re.sub(r"`[^`\n]+`", " ", cleaned)
    # Check GFM table rows with allow_lex_oc=True for pure OC phonetic columns
    if "appendix" in context:
        non_table_lines = []
        for ln in cleaned.splitlines():
            if ln.strip().startswith("|"):
                for m in ASCII_WORD_RE.finditer(ln):
                    tok = m.group(0)
                    if len(tok) >= 2 and not is_likely_roc_token(tok, allow_lex_oc=True):
                        errors.append(f"Suspected English word '{tok}' in {context} (table): {ln[:60]}")
            else:
                non_table_lines.append(ln)
        cleaned = "\n".join(non_table_lines)
    for m in ASCII_WORD_RE.finditer(cleaned):
        tok = m.group(0)
        if len(tok) == 1:
            if tok.lower() in {"a", "i"} and context == "gloss":
                errors.append(f"Suspected English word '{tok}' in {context}: {text[:60]}")
            continue
        if not allow_oc_tokens:
            errors.append(f"Non-Chinese ASCII token '{tok}' in {context}: {text[:60]}")
        elif not is_likely_roc_token(tok, allow_lex_oc=allow_lex_oc):
            errors.append(f"Suspected English word '{tok}' in {context}: {text[:60]}")


def check_simplified(text: str, context: str, errors: list):
    bad = sorted(set(ch for ch in text if ch in SIMPLIFIED_BAN))
    if bad:
        errors.append(f"Simplified-only character(s) {''.join(bad)} in {context}")


def compile_chapter(ch_num: int, seen_prior: set, narrative_only: bool = False):
    src_path = SRC_DIR / f"ch{ch_num:02d}.md"
    raw = src_path.read_text(encoding="utf-8")
    errors = []
    warnings = []

    # Split narrative vs appendix at first standalone '---'
    parts = re.split(r"\n---\s*\n", raw, maxsplit=1)
    if len(parts) != 2:
        if narrative_only:
            narrative_md, appendix_md = raw, ""
        else:
            errors.append(f"Chapter {ch_num}: Missing '---' separator between narrative and 《音韻與形態》/《習題》.")
            narrative_md, appendix_md = raw, ""
    else:
        narrative_md, appendix_md = parts
        if narrative_only:
            appendix_md = ""

    # Extract chapter title (# 第一課　...)
    nar_lines = narrative_md.strip().splitlines()
    title = ""
    body_lines = []
    for line in nar_lines:
        if not title and line.startswith("# "):
            title = line[2:].strip()
        else:
            body_lines.append(line)
    if not title:
        errors.append(f"Chapter {ch_num}: Missing '# ' title.")

    # Split paragraphs (preserve blank-line boundaries)
    raw_paras = re.split(r"\n\s*\n", "\n".join(body_lines).strip())
    taper_tier = 1 if ch_num <= 12 else (2 if ch_num <= 26 else 3)

    compiled_md_paras = []
    compiled_xhtml_paras = []
    nar_han_count = 0
    nar_unique = set()
    nar_new_chars = set()
    rubied_count = 0
    morph_count = 0
    warn_gloss_count = 0
    new_char_seen_in_ch = {}

    # Check simplified across validated portion (ignoring image paths)
    simp_target = narrative_md if narrative_only else raw
    check_simplified(re.sub(r"!\[[^\]]*\]\([^)]+\)", "", simp_target), f"ch{ch_num:02d}.md", errors)

    # Check all CJK characters across appendix exist in lexicon too
    if not narrative_only:
        for ch in set(CJK_RE.findall(appendix_md)):
            if ch not in LEX:
                errors.append(f"ch{ch_num:02d} appendix char '{ch}' missing from master_lexicon.json")

    for para in raw_paras:
        p = para.strip()
        if not p:
            continue
        # Subheadings inside narrative (e.g. ## 一、〈買櫝還珠〉)
        if p.startswith("## ") or p.startswith("### "):
            lvl = 2 if p.startswith("## ") else 3
            htext = p[lvl + 1 :].strip()
            check_zero_english_text(htext, f"ch{ch_num:02d} heading", allow_oc_tokens=True, errors=errors)
            compiled_md_paras.append(f"{'#' * lvl} {htext}")
            compiled_xhtml_paras.append(f'<h{lvl} class="scene-heading">{html.escape(htext)}</h{lvl}>')
            continue

        # Blockquote or standard paragraph
        is_quote = p.startswith("> ")
        if is_quote:
            p = "\n".join(ln[2:] if ln.startswith("> ") else ln for ln in p.splitlines()).strip()

        toks = parse_narrative_tokens(p)
        if len(toks) == 1 and toks[0][0] == "img":
            _, alt, src = toks[0]
            img_path = ROOT / src
            if not img_path.exists():
                errors.append(f"ch{ch_num:02d}: Missing image file {src}")
            check_zero_english_text(alt, f"ch{ch_num:02d} img alt", allow_oc_tokens=True, errors=errors)
            compiled_md_paras.append(f"![{alt}]({src})\n\n*圖：{alt}*")
            compiled_xhtml_paras.append(
                f'<figure class="realia-fig"><img src="{html.escape(src)}" alt="{html.escape(alt)}" />'
                f'<figcaption>{html.escape(alt)}</figcaption></figure>'
            )
            continue

        md_buf = []
        xhtml_buf = []
        for tok in toks:
            kind = tok[0]
            if kind == "gloss":
                gtext = tok[1]
                if "⚠️" in gtext:
                    warn_gloss_count += 1
                # Glosses should be Chinese + emoji (or occasional OC reading like Gwār)
                check_zero_english_text(gtext, f"ch{ch_num:02d} gloss", allow_oc_tokens=True, errors=errors)
                md_buf.append(gtext)
                xhtml_buf.append(f'<span class="gloss">{html.escape(gtext)}</span>')
            elif kind == "morph":
                mtext = tok[1].strip()
                morph_count += 1
                check_zero_english_text(mtext, f"ch{ch_num:02d} morph tag", allow_oc_tokens=True, allow_lex_oc=True, errors=errors)
                md_buf.append(f"`[{mtext}]`")
                xhtml_buf.append(f'<code class="morph">[{html.escape(mtext)}]</code>')
            elif kind == "punct":
                md_buf.append(tok[1])
                xhtml_buf.append(html.escape(tok[1]))
            elif kind == "han":
                _, ch, explicit_oc, force_ruby = tok
                nar_han_count += 1
                nar_unique.add(ch)
                if ch not in seen_prior:
                    nar_new_chars.add(ch)
                rec = LEX.get(ch)
                if not rec:
                    errors.append(f"ch{ch_num:02d}: Narrative char '{ch}' missing from master_lexicon.json")
                    md_buf.append(ch)
                    xhtml_buf.append(ch)
                    continue
                valid_ocs = {v["oc"] for v in rec["variants"]}
                if rec["is_poyin"]:
                    if explicit_oc is None:
                        errors.append(
                            f"ch{ch_num:02d}: Mandatory pòyīn char '{ch}' missing {{oc}} tag! "
                            f"Allowed: {sorted(valid_ocs)} (context: {p[:45]})"
                        )
                        oc = rec["default_oc"]
                    elif explicit_oc not in valid_ocs:
                        errors.append(
                            f"ch{ch_num:02d}: Invalid {{oc}}='{explicit_oc}' for pòyīn char '{ch}'. "
                            f"Allowed: {sorted(valid_ocs)}"
                        )
                        oc = explicit_oc
                    else:
                        oc = explicit_oc
                else:
                    if explicit_oc is not None:
                        if explicit_oc not in valid_ocs:
                            errors.append(
                                f"ch{ch_num:02d}: Override '{explicit_oc}' for '{ch}' not in lexicon variants {sorted(valid_ocs)}"
                            )
                        oc = explicit_oc
                    else:
                        oc = rec["default_oc"]

                # Determine whether to emit <ruby> based on 3-Tier Staged OC Taper
                emit_ruby = False
                if taper_tier == 1:
                    emit_ruby = True
                elif taper_tier == 2:
                    is_new = ch not in seen_prior
                    occ = new_char_seen_in_ch.get(ch, 0) + 1
                    new_char_seen_in_ch[ch] = occ
                    is_non_default_poyin = (
                        rec["is_poyin"]
                        and explicit_oc is not None
                        and explicit_oc != rec["default_oc"]
                    )
                    if force_ruby or (is_new and occ <= 2) or is_non_default_poyin:
                        emit_ruby = True
                else:
                    # Part IV (Ch. 27+): Pure unadapted text; emit ruby ONLY when explicitly flagged
                    if force_ruby:
                        emit_ruby = True

                if emit_ruby:
                    rubied_count += 1
                    seg = f"<ruby>{ch}<rt>{html.escape(oc)}</rt></ruby>"
                    md_buf.append(seg)
                    xhtml_buf.append(seg)
                else:
                    md_buf.append(ch)
                    xhtml_buf.append(ch)

        md_line = "".join(md_buf)
        xhtml_line = "".join(xhtml_buf)
        if is_quote:
            compiled_md_paras.append(f"> {md_line}")
            compiled_xhtml_paras.append(f'<blockquote class="verse"><p class="narrative">{xhtml_line}</p></blockquote>')
        else:
            compiled_md_paras.append(md_line)
            compiled_xhtml_paras.append(f'<p class="narrative">{xhtml_line}</p>')

    # Check Zero-English on appendix (allow OC tokens & BS starred forms)
    if not narrative_only:
        check_zero_english_text(appendix_md, f"ch{ch_num:02d} appendix", allow_oc_tokens=True, errors=errors)

        # Check required structural sections
        for req in ["《虛詞與句式》", "《習題》", "習題甲", "習題乙", "習題丙"]:
            if req not in appendix_md:
                errors.append(f"ch{ch_num:02d}: Missing required section '{req}'.")
        if "《音韻與形態》" not in appendix_md and "《音韻要點》" not in appendix_md:
            errors.append(f"ch{ch_num:02d}: Missing required section '《音韻與形態》' or '《音韻要點》'.")

    # Check syllabus metrics (30-chapter v2 pacing)
    if ch_num <= 5:
        lo_ch, hi_ch = 480, 780
    elif ch_num <= 10:
        lo_ch, hi_ch = 580, 920
    else:
        lo_ch, hi_ch = 650, 1020
    if not (lo_ch <= nar_han_count <= hi_ch):
        errors.append(f"ch{ch_num:02d}: Narrative char count {nar_han_count} out of range [{lo_ch}, {hi_ch}].")
    min_warn = 3 if ch_num <= 6 else 5
    if warn_gloss_count < min_warn:
        errors.append(f"ch{ch_num:02d}: Only {warn_gloss_count} '⚠️' cues (need >= {min_warn}).")
    min_morph = 0 if ch_num <= 3 else (4 if ch_num <= 10 else 6)
    if morph_count < min_morph:
        errors.append(f"ch{ch_num:02d}: Only {morph_count} '[[...]]' inline morph/xiesheng tags (need >= {min_morph}).")

    ruby_pct = (rubied_count / nar_han_count * 100.0) if nar_han_count else 0.0
    if taper_tier == 1 and rubied_count != nar_han_count:
        errors.append(f"ch{ch_num:02d}: Expected 100% ruby coverage in Part I, got {ruby_pct:.1f}%.")
    if taper_tier == 2 and not (12.0 <= ruby_pct <= 55.0):
        errors.append(f"ch{ch_num:02d}: Tier 2 taper ruby coverage {ruby_pct:.1f}% outside 12%-55% band.")
    if taper_tier == 3 and not (5.0 <= ruby_pct <= 28.0):
        errors.append(f"ch{ch_num:02d}: Tier 3 taper ruby coverage {ruby_pct:.1f}% outside 5%-28% band.")

    rep_factor = (nar_han_count / len(nar_unique)) if nar_unique else 0.0
    new_pct = (len(nar_new_chars) / len(nar_unique) * 100.0) if nar_unique else 0.0

    # Save compiled artifact
    compiled = {
        "chapter": ch_num,
        "title": title,
        "taper_tier": taper_tier,
        "narrative_chars": nar_han_count,
        "unique_chars": len(nar_unique),
        "new_chars": len(nar_new_chars),
        "new_chars_list": sorted(nar_new_chars),
        "new_char_pct": round(new_pct, 1),
        "repetition_factor": round(rep_factor, 2),
        "rubied_count": rubied_count,
        "ruby_pct": round(ruby_pct, 1),
        "warn_gloss_count": warn_gloss_count,
        "morph_tag_count": morph_count,
        "narrative_md": "\n\n".join(compiled_md_paras),
        "narrative_xhtml": "\n".join(compiled_xhtml_paras),
        "appendix_md": appendix_md.strip(),
        "errors": errors,
        "warnings": warnings,
    }
    if not narrative_only:
        (OUT_DIR / f"ch{ch_num:02d}.json").write_text(
            json.dumps(compiled, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    return compiled, nar_unique


def discover_chapters():
    nums = []
    for p in SRC_DIR.glob("ch*.md"):
        m = re.fullmatch(r"ch(\d{2})\.md", p.name)
        if m:
            nums.append(int(m.group(1)))
    return sorted(nums)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("target", nargs="?", help="Chapter file path (e.g. chapters/src/ch01.md)")
    parser.add_argument("--all", action="store_true", help="Validate and compile all chapters sequentially")
    parser.add_argument("--max-ch", type=int, default=None, help="Maximum chapter number with --all")
    parser.add_argument("--narrative-only", action="store_true", help="Validate narrative DSL only without appendix checks or writing compiled JSON")
    args = parser.parse_args()

    if args.all or args.target == "--all":
        ch_nums = discover_chapters()
        if args.max_ch is not None:
            ch_nums = [n for n in ch_nums if n <= args.max_ch]
    elif not args.target:
        parser.error("Provide a chapter file path or --all")
    else:
        m = re.search(r"ch(\d{2})\.md$", args.target)
        if not m:
            print(f"Unrecognized target: {args.target}", file=sys.stderr)
            sys.exit(2)
        target_n = int(m.group(1))
        ch_nums = [target_n]

    seen_prior = set()
    if len(ch_nums) == 1 and ch_nums[0] > 1:
        for prev in range(1, ch_nums[0]):
            pfile = OUT_DIR / f"ch{prev:02d}.json"
            if pfile.exists():
                pdata = json.loads(pfile.read_text(encoding="utf-8"))
                seen_prior.update(pdata.get("new_chars_list", []))

    total_errors = 0
    for n in ch_nums:
        sp = SRC_DIR / f"ch{n:02d}.md"
        if not sp.exists():
            print(f"CH {n:02d}: MISSING {sp}")
            total_errors += 1
            continue
        res, uniq = compile_chapter(n, seen_prior, narrative_only=args.narrative_only)
        seen_prior.update(uniq)
        status = "PASS" if not res["errors"] else "FAIL"
        print(
            f"CH {n:02d} [{status}] {res['title']} | "
            f"chars={res['narrative_chars']} uniq={res['unique_chars']} new={res['new_chars']}({res['new_char_pct']}%) "
            f"rep={res['repetition_factor']}x ruby={res['ruby_pct']}% ⚠️={res['warn_gloss_count']} []={res['morph_tag_count']}"
        )
        for w in res["warnings"]:
            print(f"  WARN: {w}")
        for e in res["errors"]:
            print(f"  ERR:  {e}")
        total_errors += len(res["errors"])

    sys.exit(1 if total_errors else 0)


if __name__ == "__main__":
    main()
