#!/usr/bin/env python3
"""Assemble validated 《雅言自通》 chapters into Markdown and EPUB 3 deliverables.

Builds:
  - yayan_zitong_vol1_ch1-14.{md,epub} (cumulative Volume 1, Ch. 1-14)
  - yayan_zitong_vol1_ch8-14.{md,epub} (standalone continuation, Ch. 8-14)
"""
import html
import json
import os
import re
import shutil
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
IMG_DIR = ROOT / "images"
COMPILED_DIR = ROOT / "chapters" / "compiled"
FRONTMATTER_SRC = ROOT / "chapters" / "src" / "frontmatter.md"
COPY_DIR = (
    Path(os.environ["YAYAN_COPY_DIR"])
    if os.environ.get("YAYAN_COPY_DIR")
    else (Path("/home/antigravity") if ROOT.parent == Path("/home/antigravity") else None)
)

LEX = json.loads((DATA / "master_lexicon.json").read_text(encoding="utf-8"))
CJK_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf]")
SVG_REF_RE = re.compile(r"images/([A-Za-z0-9_.-]+\.svg)")

CN_NUMS = {
    1: "一", 2: "二", 3: "三", 4: "四", 5: "五", 6: "六", 7: "七",
    8: "八", 9: "九", 10: "十", 11: "十一", 12: "十二", 13: "十三", 14: "十四",
    15: "十五", 16: "十六", 17: "十七", 18: "十八", 19: "十九", 20: "二十",
    21: "二十一", 22: "二十二", 23: "二十三", 24: "二十四", 25: "二十五",
    26: "二十六", 27: "二十七", 28: "二十八", 29: "二十九", 30: "三十",
}

BOOK_CSS = """@charset "UTF-8";
body {
  font-family: "Noto Serif CJK TC", "Songti TC", "Source Han Serif TC", "PMingLiU", serif;
  color: #261e1a;
  background-color: #fdfaf4;
  margin: 0 auto;
  padding: 1.2em 1.4em;
  max-width: 44em;
  line-height: 1.8;
}
h1.book-title {
  text-align: center;
  font-size: 2.2em;
  letter-spacing: 0.2em;
  margin-top: 1.4em;
  color: #2c221e;
}
h1.chapter-title {
  font-size: 1.65em;
  color: #7a2e1d;
  border-bottom: 2px solid #8c3a2b;
  padding-bottom: 0.35em;
  margin: 1.2em 0 1em 0;
  letter-spacing: 0.08em;
}
h2 {
  font-size: 1.28em;
  color: #4f2c1f;
  margin-top: 1.6em;
  border-left: 4px solid #8c3a2b;
  padding-left: 0.5em;
}
h2.scene-heading {
  font-size: 1.18em;
  border-left-color: #8c7a62;
  color: #3d3028;
}
h3 {
  font-size: 1.08em;
  color: #5a3e2b;
  margin-top: 1.2em;
}
p.narrative {
  line-height: 2.55;
  font-size: 1.16rem;
  text-align: justify;
  margin: 1.05em 0;
  text-indent: 2em;
}
blockquote.verse {
  margin: 1.2em 1.4em;
  padding: 0.6em 1.1em;
  background-color: #f6efe2;
  border-left: 3px solid #8c3a2b;
  border-radius: 3px;
}
blockquote.verse p.narrative {
  text-indent: 0;
  margin: 0.3em 0;
  line-height: 2.45;
}
ruby {
  ruby-position: over;
  ruby-align: center;
}
rt {
  font-family: "Charis SIL", "Gentium Plus", "Noto Serif", Georgia, serif;
  font-size: 0.5em;
  color: #6b3d28;
  letter-spacing: 0.01em;
  font-weight: normal;
  line-height: 1.1;
}
code.morph, code {
  font-family: "Charis SIL", "Gentium Plus", "Noto Serif", Georgia, serif;
  font-size: 0.84em;
  background-color: #f3e9d9;
  color: #7a2e1d;
  padding: 0.06em 0.3em;
  border-radius: 3px;
}
code.morph {
  margin: 0 0.14em;
  white-space: nowrap;
}
span.gloss {
  font-size: 0.86em;
  color: #3f4e41;
}
figure.realia-fig {
  margin: 1.3em auto;
  text-align: center;
  max-width: 96%;
  page-break-inside: avoid;
}
figure.realia-fig img {
  max-width: 100%;
  height: auto;
  border-radius: 4px;
}
figure.realia-fig figcaption {
  font-size: 0.86em;
  color: #5a4b40;
  margin-top: 0.35em;
}
.cover-wrap {
  text-align: center;
  margin: 0;
  padding: 0;
}
.cover-wrap img {
  max-width: 100%;
  max-height: 96vh;
  height: auto;
}
hr.section-sep {
  border: 0;
  border-top: 1.5px dashed #b9a78c;
  margin: 2em 0 1.4em 0;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 0.9em 0 1.3em 0;
  font-size: 0.92em;
  line-height: 1.5;
}
th, td {
  border: 1px solid #c9bca5;
  padding: 0.42em 0.55em;
  text-align: left;
  vertical-align: top;
}
th {
  background-color: #efe5d4;
  color: #3a2a20;
  font-weight: bold;
}
tr:nth-child(even) td {
  background-color: #faf5eb;
}
ul, ol {
  padding-left: 1.6em;
  margin: 0.6em 0 1em 0;
}
li {
  margin: 0.35em 0;
}
.chapter-meta {
  font-size: 0.85em;
  color: #6b5b4e;
  margin-bottom: 1em;
  background: #f5ede0;
  padding: 0.4em 0.8em;
  border-radius: 4px;
}
.lexicon-table {
  font-size: 0.86em;
}
"""


def inline_md_to_xhtml(text: str) -> str:
    """Convert inline markdown (**bold**, *italic*, `code`) safely to XHTML."""
    parts = re.split(r"(`[^`\n]+`)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) >= 2:
            out.append(f"<code>{html.escape(part[1:-1])}</code>")
        else:
            escaped = html.escape(part)
            escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
            escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
            out.append(escaped)
    return "".join(out)


def md_block_to_xhtml(md: str) -> str:
    """Convert standard GFM subset (headings, tables, lists, paragraphs, blockquotes) to strict XHTML5."""
    lines = md.splitlines()
    out = []
    i = 0
    n = len(lines)

    while i < n:
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        if re.fullmatch(r"---+", ln.strip()):
            out.append('<hr class="section-sep" />')
            i += 1
            continue
        m_h = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m_h:
            lvl = len(m_h.group(1))
            cls = ' class="chapter-title"' if lvl == 1 else ""
            out.append(f"<h{lvl}{cls}>{inline_md_to_xhtml(m_h.group(2).strip())}</h{lvl}>")
            i += 1
            continue
        if ln.strip().startswith("|") and i + 1 < n and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lines[i + 1]):
            headers = [c.strip() for c in ln.strip().strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            thead = "<thead><tr>" + "".join(f"<th>{inline_md_to_xhtml(h)}</th>" for h in headers) + "</tr></thead>"
            tbody_rows = []
            for r in rows:
                while len(r) < len(headers):
                    r.append("")
                tbody_rows.append(
                    "<tr>" + "".join(f"<td>{inline_md_to_xhtml(c)}</td>" for c in r[: len(headers)]) + "</tr>"
                )
            out.append("<table>" + thead + "<tbody>" + "".join(tbody_rows) + "</tbody></table>")
            continue
        if re.match(r"^\s*[-*]\s+", ln):
            items = []
            while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                item_txt = re.sub(r"^\s*[-*]\s+", "", lines[i]).strip()
                items.append(f"<li>{inline_md_to_xhtml(item_txt)}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        if re.match(r"^\s*\d+\.\s+", ln):
            items = []
            while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                item_txt = re.sub(r"^\s*\d+\.\s+", "", lines[i]).strip()
                items.append(f"<li>{inline_md_to_xhtml(item_txt)}</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue
        if ln.startswith("> "):
            qlines = []
            while i < n and lines[i].startswith("> "):
                qlines.append(lines[i][2:].strip())
                i += 1
            out.append("<blockquote><p>" + "<br />".join(inline_md_to_xhtml(q) for q in qlines) + "</p></blockquote>")
            continue
        plines = []
        while i < n and lines[i].strip() and not re.match(r"^(#{1,4}\s|\s*[-*]\s|\s*\d+\.\s|\s*\||>\s|---+)", lines[i]):
            plines.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline_md_to_xhtml(' '.join(plines))}</p>")

    return "\n".join(out)


def wrap_xhtml(title: str, body_html: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="zh-Hant" lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" type="text/css" href="styles/book.css" />
</head>
<body>
{body_html}
</body>
</html>
'''


def extract_narrative_han_chars(ch: dict) -> list:
    """Extract ordered unique Han characters from a chapter's narrative body (excluding glosses/tags/ruby)."""
    nar = ch["narrative_md"]
    nar = re.sub(r"<rt>[^<]*</rt>", "", nar)
    nar = re.sub(r"<[^>]+>", "", nar)
    nar = re.sub(r"（[^）]*）", "", nar)
    nar = re.sub(r"`\[[^\]]*\]`", "", nar)
    nar = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", nar)
    return CJK_RE.findall(nar)


def build_lexicon_backmatter(chapters: list, start_ch: int, end_ch: int):
    """Build pure Traditional Chinese backmatter lexicon covering all unique chars in the edition's narratives."""
    first_seen = {}
    for ch in chapters:
        cn = ch["chapter"]
        for c in extract_narrative_han_chars(ch):
            if c in LEX and c not in first_seen:
                first_seen[c] = cn

    ordered = sorted(first_seen.keys(), key=lambda c: (first_seen[c], ord(c)))
    range_label = f"第{CN_NUMS[start_ch]}至{CN_NUMS[end_ch]}課"
    md_lines = [
        f"# 雅言字彙總表（{range_label}）",
        "",
        f"下表收錄{range_label}正文所見全部正字（依本冊首見課次排列），共計 {len(ordered)} 字，以《白一平—沙加爾》上古音系為準：",
        "",
        "| 正字 | 上古構擬 | 雅言讀音 | 首見課次 | 破音／備註 |",
        "| --- | --- | --- | --- | --- |",
    ]
    xhtml_rows = []
    for c in ordered:
        rec = LEX.get(c, {})
        bs = rec.get("default_bs", "")
        oc = rec.get("default_oc", "")
        ch_num = f"第{CN_NUMS[first_seen[c]]}課"
        if rec.get("is_poyin"):
            note = "破音：" + "／".join(
                f"{v['oc']}（{v['note']}）" if v.get("note") else v["oc"]
                for v in rec.get("variants", [])
            )
        else:
            notes = [v.get("note", "") for v in rec.get("variants", []) if v.get("note")]
            note = notes[0] if notes else "單讀"
        note = re.sub(r"[A-Za-z]{4,}", "", note).strip() or "單讀"
        md_lines.append(f"| {c} | `{bs}` | `{oc}` | {ch_num} | {note} |")
        xhtml_rows.append(
            f"<tr><td>{html.escape(c)}</td><td><code>{html.escape(bs)}</code></td>"
            f"<td><code>{html.escape(oc)}</code></td><td>{ch_num}</td><td>{html.escape(note)}</td></tr>"
        )

    lex_xhtml = (
        f'<h1 class="chapter-title">雅言字彙總表（{range_label}）</h1>'
        f'<p>下表收錄{range_label}正文所見全部正字（依本冊首見課次排列），共計 '
        + str(len(ordered))
        + ' 字，以《白一平—沙加爾》上古音系為準。</p>'
        '<table class="lexicon-table">'
        '<thead><tr><th>正字</th><th>上古構擬</th><th>雅言讀音</th><th>首見課次</th><th>破音／備註</th></tr></thead>'
        '<tbody>' + "".join(xhtml_rows) + '</tbody></table>'
    )
    return "\n".join(md_lines), lex_xhtml, len(ordered)


def chapter_taper_md(ch: dict) -> str:
    cn = ch["chapter"]
    if cn <= 10:
        label = "第一部全字注音（虛詞築基，無諧聲表）"
    elif cn <= 12:
        label = "第二部全字注音（諧聲入門）"
    elif cn <= 20:
        label = f"第二部漸減注音——新字首二見、諧聲、破音與韻腳注音（注音率 {ch['ruby_pct']}%）"
    elif cn <= 26:
        label = f"第三部漸減注音——新字首二見、諧聲、破音與韻腳注音（注音率 {ch['ruby_pct']}%）"
    else:
        label = f"第四部先秦原典直讀——僅標罕字、關鍵破音、諧聲與韻腳（注音率 {ch['ruby_pct']}%）"
    return f"（本課正文：{label}，共 {ch['narrative_chars']} 字｜新字 {ch['new_chars']} 字）"


def chapter_taper_epub(ch: dict) -> str:
    cn = ch["chapter"]
    if cn <= 10:
        return f"第一部・全字注音（虛詞築基）｜正文 {ch['narrative_chars']} 字｜新字 {ch['new_chars']} 字"
    if cn <= 12:
        return f"第二部・全字注音（諧聲入門）｜正文 {ch['narrative_chars']} 字｜新字 {ch['new_chars']} 字"
    if cn <= 20:
        return (
            f"第二部・漸減注音（新字、諧聲、破音與韻腳注音）｜"
            f"正文 {ch['narrative_chars']} 字｜新字 {ch['new_chars']} 字｜注音率 {ch['ruby_pct']}%"
        )
    if cn <= 26:
        return (
            f"第三部・漸減注音（新字、諧聲、破音與韻腳注音）｜"
            f"正文 {ch['narrative_chars']} 字｜新字 {ch['new_chars']} 字｜注音率 {ch['ruby_pct']}%"
        )
    return (
        f"第四部・先秦原典直讀（僅標罕字、關鍵破音、諧聲與韻腳）｜"
        f"正文 {ch['narrative_chars']} 字｜新字 {ch['new_chars']} 字｜注音率 {ch['ruby_pct']}%"
    )


def build_edition(start_ch: int, end_ch: int, stem: str, cover_name: str, title_full: str, cover_alt: str, book_id: str, subtitle_md: str):
    chapters = []
    for n in range(start_ch, end_ch + 1):
        cpath = COMPILED_DIR / f"ch{n:02d}.json"
        if not cpath.exists():
            raise FileNotFoundError(f"Missing compiled chapter {cpath}. Run validate_chapter.py --all first.")
        data = json.loads(cpath.read_text(encoding="utf-8"))
        if data.get("errors"):
            raise RuntimeError(f"Chapter {n} has validation errors: {data['errors']}")
        chapters.append(data)

    frontmatter_md = FRONTMATTER_SRC.read_text(encoding="utf-8").strip()
    lex_md, lex_xhtml, total_uniq = build_lexicon_backmatter(chapters, start_ch, end_ch)

    out_md = ROOT / f"{stem}.md"
    out_epub = ROOT / f"{stem}.epub"
    copy_md = COPY_DIR / f"{stem}.md" if COPY_DIR else None
    copy_epub = COPY_DIR / f"{stem}.epub" if COPY_DIR else None

    # 1. Build Master Markdown Deliverable
    md_parts = [
        f"# {title_full}",
        "",
        f"![{cover_alt}](images/{cover_name})",
        "",
        f"*{subtitle_md}*",
        "",
        "---",
        "",
        "## 目錄",
        "",
        "- 《雅言自通》凡例與音系表",
    ]
    for ch in chapters:
        md_parts.append(f"- {ch['title']}")
    md_parts.append(f"- 雅言字彙總表（共 {total_uniq} 字）")
    md_parts.extend(["", "---", "", frontmatter_md, ""])

    for ch in chapters:
        md_parts.extend([
            "---",
            "",
            f"# {ch['title']}",
            "",
            chapter_taper_md(ch),
            "",
            ch["narrative_md"],
            "",
            "---",
            "",
            ch["appendix_md"],
            "",
        ])

    md_parts.extend(["---", "", lex_md, ""])
    full_md = "\n".join(md_parts)
    out_md.write_text(full_md, encoding="utf-8")
    if copy_md:
        shutil.copy2(out_md, copy_md)
        print(f"Wrote Markdown: {out_md} ({len(full_md)} chars, {total_uniq} uniq lexicon) -> copied to {copy_md}")
    else:
        print(f"Wrote Markdown: {out_md} ({len(full_md)} chars, {total_uniq} uniq lexicon)")

    # 2. Collect ONLY SVGs used in this edition (cover + referenced chapter SVGs)
    used_svgs = {cover_name}
    for ch in chapters:
        for m in SVG_REF_RE.findall(ch["narrative_md"] + "\n" + ch["narrative_xhtml"]):
            used_svgs.add(m)
    svg_files = []
    for name in sorted(used_svgs):
        p = IMG_DIR / name
        if not p.exists():
            raise FileNotFoundError(f"Missing referenced SVG: {p}")
        svg_files.append(p)

    # 3. Build Standards-Compliant EPUB 3
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    cover_xhtml = wrap_xhtml(
        cover_alt,
        f'<div class="cover-wrap"><img src="images/{cover_name}" alt="{html.escape(cover_alt)}" /></div>',
    )
    fm_xhtml = wrap_xhtml("凡例與人物表", md_block_to_xhtml(frontmatter_md))
    ch_xhtmls = []
    for ch in chapters:
        body = (
            f'<h1 class="chapter-title">{html.escape(ch["title"])}</h1>'
            f'<div class="chapter-meta">{html.escape(chapter_taper_epub(ch))}</div>'
            f'{ch["narrative_xhtml"]}'
            '<hr class="section-sep" />'
            f'{md_block_to_xhtml(ch["appendix_md"])}'
        )
        ch_xhtmls.append((f"ch{ch['chapter']:02d}.xhtml", ch["title"], wrap_xhtml(ch["title"], body)))
    lex_doc = wrap_xhtml("雅言字彙總表", lex_xhtml)

    nav_items = ['<li><a href="frontmatter.xhtml">凡例與音系表</a></li>']
    for fname, title, _ in ch_xhtmls:
        nav_items.append(f'<li><a href="{fname}">{html.escape(title)}</a></li>')
    nav_items.append('<li><a href="lexicon.xhtml">雅言字彙總表</a></li>')
    nav_xhtml = f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="zh-Hant" lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <title>目錄</title>
  <link rel="stylesheet" type="text/css" href="styles/book.css" />
</head>
<body>
  <nav epub:type="toc" id="toc">
    <h1 class="chapter-title">目錄</h1>
    <ol>
      {"".join(nav_items)}
    </ol>
  </nav>
</body>
</html>
'''

    ncx_points = []
    play_order = 1
    for fname, title in [("frontmatter.xhtml", "凡例與音系表")] + [(f, t) for f, t, _ in ch_xhtmls] + [("lexicon.xhtml", "雅言字彙總表")]:
        ncx_points.append(
            f'<navPoint id="np-{play_order}" playOrder="{play_order}">'
            f'<navLabel><text>{html.escape(title)}</text></navLabel>'
            f'<content src="{fname}" /></navPoint>'
        )
        play_order += 1
    toc_ncx = f'''<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head>
    <meta name="dtb:uid" content="{book_id}" />
    <meta name="dtb:depth" content="1" />
    <meta name="dtb:totalPageCount" content="0" />
    <meta name="dtb:maxPageNumber" content="0" />
  </head>
  <docTitle><text>{html.escape(title_full)}</text></docTitle>
  <navMap>
    {"".join(ncx_points)}
  </navMap>
</ncx>
'''

    manifest_items = [
        '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav" />',
        '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml" />',
        '<item id="css" href="styles/book.css" media-type="text/css" />',
        '<item id="cover" href="cover.xhtml" media-type="application/xhtml+xml" />',
        '<item id="frontmatter" href="frontmatter.xhtml" media-type="application/xhtml+xml" />',
    ]
    spine_items = [
        '<itemref idref="cover" />',
        '<itemref idref="frontmatter" />',
    ]
    for fname, _, _ in ch_xhtmls:
        cid = fname.replace(".xhtml", "")
        manifest_items.append(f'<item id="{cid}" href="{fname}" media-type="application/xhtml+xml" />')
        spine_items.append(f'<itemref idref="{cid}" />')
    manifest_items.append('<item id="lexicon" href="lexicon.xhtml" media-type="application/xhtml+xml" />')
    spine_items.append('<itemref idref="lexicon" />')

    for idx, sf in enumerate(svg_files, 1):
        props = ' properties="cover-image"' if sf.name == cover_name else ""
        manifest_items.append(
            f'<item id="img-{idx:02d}" href="images/{sf.name}" media-type="image/svg+xml"{props} />'
        )

    content_opf = f'''<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" xml:lang="zh-Hant" unique-identifier="bookid">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="bookid">{book_id}</dc:identifier>
    <dc:title>{html.escape(title_full)}</dc:title>
    <dc:language>zh-Hant</dc:language>
    <dc:creator>雅言自通編纂會</dc:creator>
    <dc:description>先秦雅言直讀沉浸式讀本，依白一平—沙加爾上古音系校訂，無譯文、無旁注。</dc:description>
    <meta property="dcterms:modified">{now_iso}</meta>
  </metadata>
  <manifest>
    {chr(10) + "    ".join(manifest_items)}
  </manifest>
  <spine toc="ncx">
    {chr(10) + "    ".join(spine_items)}
  </spine>
</package>
'''

    container_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml" />
  </rootfiles>
</container>
'''

    with zipfile.ZipFile(out_epub, "w") as zf:
        mi = zipfile.ZipInfo("mimetype")
        mi.compress_type = zipfile.ZIP_STORED
        zf.writestr(mi, b"application/epub+zip")
        zf.writestr("META-INF/container.xml", container_xml.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/content.opf", content_opf.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/nav.xhtml", nav_xhtml.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/toc.ncx", toc_ncx.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/styles/book.css", BOOK_CSS.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/cover.xhtml", cover_xhtml.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/frontmatter.xhtml", fm_xhtml.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        for fname, _, doc in ch_xhtmls:
            zf.writestr(f"OEBPS/{fname}", doc.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/lexicon.xhtml", lex_doc.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        for sf in svg_files:
            zf.writestr(f"OEBPS/images/{sf.name}", sf.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)

    if copy_epub:
        shutil.copy2(out_epub, copy_epub)
        print(f"Wrote EPUB 3: {out_epub} ({out_epub.stat().st_size} bytes, {len(svg_files)} SVGs) -> copied to {copy_epub}")
    else:
        print(f"Wrote EPUB 3: {out_epub} ({out_epub.stat().st_size} bytes, {len(svg_files)} SVGs)")


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview-ch1-6", action="store_true", help="Build only Wave 1 preview (Ch. 1-6)")
    parser.add_argument("--preview-ch1-12", action="store_true", help="Build only Wave 1+2 preview (Ch. 1-12)")
    parser.add_argument("--max-ch", type=int, default=None, help="Build cumulative v2 preview Ch. 1..N")
    parser.add_argument("--range", nargs=2, type=int, metavar=("START", "END"), help="Build custom chapter range START END")
    parser.add_argument("--stem", type=str, default=None, help="Output file stem for --max-ch or --range")
    args = parser.parse_args()

    if args.range:
        start_ch, end_ch = args.range
        stem = args.stem or f"yayan_zitong_vol1_ch{start_ch}-{end_ch}_preview"
        cand_cover = f"cover_ch{start_ch}-{end_ch}.svg"
        cover_name = cand_cover if (IMG_DIR / cand_cover).exists() else ("cover_ch1-12.svg" if end_ch <= 12 and (IMG_DIR / "cover_ch1-12.svg").exists() else "cover.svg")
        cn_range = f"第{CN_NUMS.get(start_ch, str(start_ch))}至{CN_NUMS.get(end_ch, str(end_ch))}課"
        build_edition(
            start_ch=start_ch,
            end_ch=end_ch,
            stem=stem,
            cover_name=cover_name,
            title_full=f"雅言自通（卷一・試讀本：{cn_range}）",
            cover_alt=f"雅言自通 卷一 {cn_range} 試讀本 封面",
            book_id=f"urn:uuid:yayan-zitong-vol1-ch{start_ch}-{end_ch}-preview-2026",
            subtitle_md=f"白一平・沙加爾上古音系校訂本｜新版試讀：{cn_range}　直讀雅言・循序漸進",
        )
        return
    if args.max_ch is not None:
        n = args.max_ch
        stem = args.stem or f"yayan_zitong_vol1_ch1-{n}_preview"
        cand_cover = f"cover_ch1-{n}.svg"
        cover_name = cand_cover if (IMG_DIR / cand_cover).exists() else ("cover_ch1-12.svg" if n <= 12 and (IMG_DIR / "cover_ch1-12.svg").exists() else "cover.svg")
        cn_range = f"第一至{CN_NUMS.get(n, str(n))}課"
        build_edition(
            start_ch=1,
            end_ch=n,
            stem=stem,
            cover_name=cover_name,
            title_full=f"雅言自通（卷一・試讀本：{cn_range}）",
            cover_alt=f"雅言自通 卷一 {cn_range} 試讀本 封面",
            book_id=f"urn:uuid:yayan-zitong-vol1-ch1-{n}-preview-2026",
            subtitle_md=f"白一平・沙加爾上古音系校訂本｜新版試讀：{cn_range}　直讀雅言・循序漸進",
        )
        return
    if args.preview_ch1_6:
        build_edition(
            start_ch=1,
            end_ch=6,
            stem="yayan_zitong_vol1_ch1-6_preview",
            cover_name="cover_ch1-6.svg",
            title_full="雅言自通（卷一・試讀本：第一至六課）",
            cover_alt="雅言自通 卷一 第一至六課 試讀本 封面",
            book_id="urn:uuid:yayan-zitong-vol1-ch1-6-preview-2026",
            subtitle_md="白一平・沙加爾上古音系校訂本｜新版試讀：第一至六課　零跳躍虛詞築基・直讀雅言",
        )
        return
    if args.preview_ch1_12:
        build_edition(
            start_ch=1,
            end_ch=12,
            stem="yayan_zitong_vol1_ch1-12_preview",
            cover_name="cover_ch1-12.svg",
            title_full="雅言自通（卷一・試讀本：第一至十二課）",
            cover_alt="雅言自通 卷一 第一至十二課 試讀本 封面",
            book_id="urn:uuid:yayan-zitong-vol1-ch1-12-preview-2026",
            subtitle_md="白一平・沙加爾上古音系校訂本｜新版試讀：第一至十二課　虛詞築基・諧聲入門・先秦寓言",
        )
        return

    build_edition(
        start_ch=1,
        end_ch=7,
        stem="yayan_zitong_vol1_ch1-7",
        cover_name="cover.svg",
        title_full="雅言自通（卷一・新鄭篇：第一至七課）",
        cover_alt="雅言自通 卷一 第一至七課 封面",
        book_id="urn:uuid:yayan-zitong-vol1-ch1-7-2026",
        subtitle_md="白一平・沙加爾上古音系校訂本｜第一至七課　直讀雅言・無注自通",
    )
    build_edition(
        start_ch=1,
        end_ch=14,
        stem="yayan_zitong_vol1_ch1-14",
        cover_name="cover_ch1-14.svg",
        title_full="雅言自通（卷一・新鄭篇：第一至十四課）",
        cover_alt="雅言自通 卷一 第一至十四課 封面",
        book_id="urn:uuid:yayan-zitong-vol1-ch1-14-2026",
        subtitle_md="白一平・沙加爾上古音系校訂本｜第一至十四課　直讀雅言・無注自通",
    )
    build_edition(
        start_ch=8,
        end_ch=14,
        stem="yayan_zitong_vol1_ch8-14",
        cover_name="cover_ch8-14.svg",
        title_full="雅言自通（卷一・續篇：第八至十四課）",
        cover_alt="雅言自通 卷一 第八至十四課 封面",
        book_id="urn:uuid:yayan-zitong-vol1-ch8-14-2026",
        subtitle_md="白一平・沙加爾上古音系校訂本｜第八至十四課　韓非寓言與詩經原典",
    )


if __name__ == "__main__":
    main()
