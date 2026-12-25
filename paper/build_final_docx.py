#!/usr/bin/env python3
"""Build the anonymous, typeset final manuscript from the Markdown master.

The Markdown file remains the textual source of truth. This script adds only
print layout (cover, running header, page numbers, captions, table styling).
It intentionally writes no author name or contact details.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
MD_PATH = ROOT / "research-paper" / "CONTROL-CYBERNETICS-AI-zh.md"
OUT_DIR = ROOT / "research-paper" / "final"
OUT_PATH = OUT_DIR / "可执行控制论_匿名终稿.docx"


def set_run_font(run, *, east="宋体", latin="Times New Roman", size=12, bold=None,
                 italic=None, color=None):
    run.font.name = latin
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = RGBColor(*color)
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    rfonts.set(qn("w:ascii"), latin)
    rfonts.set(qn("w:hAnsi"), latin)
    rfonts.set(qn("w:eastAsia"), east)


INLINE_RE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)")


def add_inline(paragraph, text, *, size=12, font_color=None):
    """Render the small inline Markdown subset used by the manuscript."""
    for part in INLINE_RE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            run = paragraph.add_run(part[2:-2])
            set_run_font(run, size=size, bold=True, color=font_color)
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            run = paragraph.add_run(part[1:-1])
            set_run_font(run, east="宋体", latin="Consolas", size=max(8.5, size - 0.5),
                         color=font_color)
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            run = paragraph.add_run(part[1:-1])
            set_run_font(run, size=size, italic=True, color=font_color)
        else:
            run = paragraph.add_run(part)
            set_run_font(run, size=size, color=font_color)
    return paragraph


def set_paragraph_border(paragraph, *, bottom=False, color="B8C4D6", size="8"):
    ppr = paragraph._p.get_or_add_pPr()
    pbdr = ppr.find(qn("w:pBdr"))
    if pbdr is None:
        pbdr = OxmlElement("w:pBdr")
        ppr.insert_element_before(
            pbdr,
            "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap",
            "w:overflowPunct", "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN",
            "w:bidi", "w:adjustRightInd", "w:snapToGrid", "w:spacing", "w:ind",
            "w:contextualSpacing", "w:mirrorIndents", "w:suppressOverlap", "w:jc",
            "w:textDirection", "w:textAlignment", "w:textboxTightWrap",
            "w:outlineLvl", "w:divId", "w:cnfStyle", "w:rPr", "w:sectPr", "w:pPrChange",
        )
    edge = OxmlElement("w:bottom" if bottom else "w:top")
    edge.set(qn("w:val"), "single")
    edge.set(qn("w:sz"), size)
    edge.set(qn("w:space"), "6")
    edge.set(qn("w:color"), color)
    pbdr.append(edge)


def add_page_field(paragraph, instruction, *, size=9, color=(0x66, 0x66, 0x66)):
    run = paragraph.add_run()
    set_run_font(run, size=size, color=color)
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {instruction} "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for node in (begin, instr, separate, text, end):
        run._r.append(node)


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.insert_element_before(
            shd,
            "w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText", "w:vAlign",
            "w:hideMark", "w:headers", "w:cellIns", "w:cellDel", "w:cellMerge",
            "w:tcPrChange",
        )
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    header = OxmlElement("w:tblHeader")
    header.set(qn("w:val"), "true")
    tr_pr.append(header)


def add_table(doc, rows, *, caption, table_no):
    cap = doc.add_paragraph(style="TableCaption")
    add_inline(cap, f"表 {table_no}　{caption}", size=10.5)
    for run in cap.runs:
        set_run_font(run, east="黑体", latin="Arial", size=10.5, bold=True)

    cols = max(len(r) for r in rows)
    table = doc.add_table(rows=len(rows), cols=cols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    font_size = 8.2 if cols >= 5 else 9.2
    for r_idx, row_values in enumerate(rows):
        row_values = row_values + [""] * (cols - len(row_values))
        for c_idx, value in enumerate(row_values):
            cell = table.cell(r_idx, c_idx)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.first_line_indent = Pt(0)
            p.paragraph_format.left_indent = Pt(0)
            p.paragraph_format.right_indent = Pt(0)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            add_inline(p, value, size=font_size)
            if r_idx == 0:
                for run in p.runs:
                    run.bold = True
                set_cell_shading(cell, "DCE6F2")
            elif r_idx % 2 == 0:
                set_cell_shading(cell, "F5F8FC")
    set_repeat_table_header(table.rows[0])
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(0)
    spacer.paragraph_format.line_spacing = 1.0
    return table


def add_body_paragraph(doc, text):
    p = doc.add_paragraph(style="Normal")
    add_inline(p, text, size=12)
    return p


def add_code_line(doc, text):
    p = doc.add_paragraph(style="Normal")
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.left_indent = Cm(0.45)
    pf.right_indent = Cm(0.2)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.0
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text if text else " ")
    set_run_font(run, east="宋体", latin="Consolas", size=9.5)
    return p


def make_style(doc, name, *, size, east, latin, bold=False, before=0, after=0,
               line=1.3, first=None, left=None, right=None, keep=False,
               align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    styles = doc.styles
    try:
        st = styles[name]
    except KeyError:
        st = styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = styles["Normal"]
    st.font.name = latin
    st.font.size = Pt(size)
    st.font.bold = bold
    st.font.color.rgb = RGBColor(0, 0, 0)
    rpr = st.element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    rfonts.set(qn("w:ascii"), latin)
    rfonts.set(qn("w:hAnsi"), latin)
    rfonts.set(qn("w:eastAsia"), east)
    pf = st.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    pf.keep_with_next = keep
    pf.alignment = align
    pf.first_line_indent = None if first is None else Pt(first)
    pf.left_indent = None if left is None else Cm(left)
    pf.right_indent = None if right is None else Cm(right)
    return st


def markdown_blocks(lines):
    """Yield ('heading1'|'heading2'|'paragraph'|'table'|'code', payload)."""
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i].rstrip("\n")
        if not line.strip():
            i += 1
            continue
        if line.strip() == "<!-- BODY-END -->":
            i += 1
            continue
        if line.startswith("## "):
            yield "heading1", line[3:].strip()
            i += 1
            continue
        if line.startswith("### "):
            yield "heading2", line[4:].strip()
            i += 1
            continue
        if line.strip().startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i].rstrip("\n"))
                i += 1
            i += 1
            yield "code", buf
            continue
        if line.startswith("|") and i + 1 < n and re.match(r"^\|\s*:?-{3,}", lines[i + 1]):
            table_lines = []
            while i < n and lines[i].startswith("|"):
                table_lines.append(lines[i].rstrip("\n"))
                i += 1
            rows = []
            for t_idx, t_line in enumerate(table_lines):
                if t_idx == 1:
                    continue
                cells = [c.strip() for c in t_line.strip().strip("|").split("|")]
                rows.append(cells)
            yield "table", rows
            continue
        # Ordinary paragraph: consume until blank or a recognised block.
        buf = [line.strip()]
        i += 1
        while i < n:
            nxt = lines[i].rstrip("\n")
            if not nxt.strip() or nxt.startswith("## ") or nxt.startswith("### ") or nxt.startswith("|") or nxt.strip().startswith("```"):
                break
            buf.append(nxt.strip())
            i += 1
        yield "paragraph", "".join(buf)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    src = MD_PATH.read_text(encoding="utf-8")
    lines = src.splitlines()
    title = next(l[2:].strip() for l in lines if l.startswith("# "))
    subtitle = next(l[4:].strip() for l in lines if l.startswith("### "))

    # Body word count (exclusive of references and appendices), for cover only.
    body = src.split("<!-- BODY-END -->", 1)[0]
    body_han = len(re.findall(r"[\u4e00-\u9fff]", body))
    abstract_han = len(re.findall(r"[\u4e00-\u9fff]", body.split("**关键词：**", 1)[0]))
    keywords_line = next(l for l in lines if l.startswith("**关键词：**"))
    keywords = keywords_line.replace("**关键词：**", "").strip()
    keyword_count = len([k for k in re.split(r"[；;]", keywords) if k.strip()])

    doc = Document()
    # Start with a clean page: A4, standard manuscript margins, Chinese body 宋体/Times.
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.8)
    section.header_distance = Cm(1.25)
    section.footer_distance = Cm(1.25)

    make_style(doc, "Normal", size=12, east="宋体", latin="Times New Roman",
               line=1.5, first=24)
    make_style(doc, "Heading 1", size=15, east="黑体", latin="Arial", bold=True,
               before=18, after=8, line=1.25, first=0, keep=True,
               align=WD_ALIGN_PARAGRAPH.LEFT)
    make_style(doc, "Heading 2", size=13, east="黑体", latin="Arial", bold=True,
               before=10, after=5, line=1.3, first=0, keep=True,
               align=WD_ALIGN_PARAGRAPH.LEFT)
    make_style(doc, "TableCaption", size=10.5, east="黑体", latin="Arial", bold=True,
               before=6, after=3, line=1.2, first=0, keep=True,
               align=WD_ALIGN_PARAGRAPH.CENTER)
    make_style(doc, "ReferenceText", size=10.5, east="宋体", latin="Times New Roman",
               line=1.25, first=0, left=0.74, after=3,
               align=WD_ALIGN_PARAGRAPH.LEFT)
    doc.styles["ReferenceText"].paragraph_format.first_line_indent = Cm(-0.74)

    # Core properties are deliberately anonymous.
    cp = doc.core_properties
    cp.title = title
    cp.subject = subtitle
    cp.author = ""
    cp.last_modified_by = ""
    cp.keywords = keywords + "；有限带宽；运行时控制；智能体治理；DeepSeek Harness；可复现研究"
    cp.comments = "匿名预印本；正文与投稿包不含作者姓名、单位或联系信息。"
    cp.category = "计算机科学与技术；控制科学与工程"

    # Cover page.
    p = doc.add_paragraph(style="Normal")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_before = Pt(125)
    p.paragraph_format.space_after = Pt(18)
    p.paragraph_format.line_spacing = 1.2
    add_inline(p, "可执行控制论：", size=25)
    for run in p.runs:
        set_run_font(run, east="黑体", latin="Arial", size=25, bold=True)

    p = doc.add_paragraph(style="Normal")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_after = Pt(28)
    p.paragraph_format.line_spacing = 1.25
    add_inline(p, "大语言模型智能体的运行时反馈、约束与异常路由", size=20)
    for run in p.runs:
        set_run_font(run, east="黑体", latin="Arial", size=20, bold=True)

    p = doc.add_paragraph(style="Normal")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    add_inline(p, "——" + subtitle, size=13.5)
    for run in p.runs:
        set_run_font(run, east="宋体", latin="Times New Roman", size=13.5)

    rule = doc.add_paragraph(style="Normal")
    rule.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rule.paragraph_format.first_line_indent = Pt(0)
    rule.paragraph_format.space_before = Pt(12)
    rule.paragraph_format.space_after = Pt(30)
    set_paragraph_border(rule, bottom=True, color="8EA9C1", size="12")

    for text, size, bold, color in [
        ("匿名预印本", 16, True, (0x1F, 0x3A, 0x5F)),
        ("2026 年 12 月 25 日", 12, False, (0x40, 0x40, 0x40)),
    ]:
        p = doc.add_paragraph(style="Normal")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Pt(0)
        p.paragraph_format.space_after = Pt(8)
        r = p.add_run(text)
        set_run_font(r, east="黑体" if bold else "宋体", latin="Arial" if bold else "Times New Roman",
                     size=size, bold=bold, color=color)

    p = doc.add_paragraph(style="Normal")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_before = Pt(70)
    p.paragraph_format.space_after = Pt(5)
    r = p.add_run(f"正文 {body_han:,} 个汉字（摘要 {abstract_han} 个汉字） · {keyword_count} 个关键词 · 附录 A–D")
    set_run_font(r, size=10.5, color=(0x55, 0x60, 0x70))

    p = doc.add_paragraph(style="Normal")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("匿名发表版本：不包含作者姓名、单位或联系信息")
    set_run_font(r, size=10.5, color=(0x55, 0x60, 0x70))

    # New section for the body with running header, page numbers and restart numbering.
    body_section = doc.add_section(WD_SECTION.NEW_PAGE)
    body_section.page_width = Cm(21.0)
    body_section.page_height = Cm(29.7)
    body_section.top_margin = Cm(2.54)
    body_section.bottom_margin = Cm(2.54)
    body_section.left_margin = Cm(3.0)
    body_section.right_margin = Cm(2.8)
    body_section.header_distance = Cm(1.25)
    body_section.footer_distance = Cm(1.25)
    sect_pr = body_section._sectPr
    pg_num_type = sect_pr.find(qn("w:pgNumType"))
    if pg_num_type is None:
        pg_num_type = OxmlElement("w:pgNumType")
        sect_pr.insert_element_before(
            pg_num_type,
            "w:cols", "w:formProt", "w:vAlign", "w:noEndnote", "w:titlePg",
            "w:textDirection", "w:bidi", "w:rtlGutter", "w:docGrid",
            "w:printerSettings", "w:sectPrChange",
        )
    pg_num_type.set(qn("w:start"), "1")

    body_section.header.is_linked_to_previous = False
    hp = body_section.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    hp.paragraph_format.space_after = Pt(0)
    hr = hp.add_run("可执行控制论：大语言模型智能体的运行时反馈、约束与异常路由")
    set_run_font(hr, size=8.5, color=(0x66, 0x66, 0x66))
    set_paragraph_border(hp, bottom=True, color="B8C4D6", size="4")

    body_section.footer.is_linked_to_previous = False
    fp = body_section.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.paragraph_format.space_before = Pt(0)
    r = fp.add_run("第 ")
    set_run_font(r, size=9, color=(0x66, 0x66, 0x66))
    add_page_field(fp, "PAGE")
    r = fp.add_run(" 页 / 共 ")
    set_run_font(r, size=9, color=(0x66, 0x66, 0x66))
    add_page_field(fp, "SECTIONPAGES")
    r = fp.add_run(" 页")
    set_run_font(r, size=9, color=(0x66, 0x66, 0x66))

    # Word recalculates PAGE/NUMPAGES when rendering; request field updates on open.
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        upd = OxmlElement("w:updateFields")
        upd.set(qn("w:val"), "true")
        settings.insert_element_before(
            upd,
            "w:hdrShapeDefaults", "w:footnotePr", "w:endnotePr", "w:compat",
            "w:docVars", "w:rsids", "m:mathPr", "w:attachedSchema",
            "w:themeFontLang", "w:clrSchemeMapping", "w:doNotIncludeSubdocsInStats",
            "w:doNotAutoCompressPictures", "w:forceUpgrade", "w:captions",
            "w:readModeInkLockDown", "w:smartTagType", "w:schemaLibrary",
            "w:shapeDefaults", "w:doNotEmbedSmartTags", "w:decimalSymbol",
            "w:listSeparator",
        )

    # Parse the Markdown after the subtitle line. The very first ### is the subtitle; skip it.
    subtitle_index = next(i for i, l in enumerate(lines) if l.startswith("### "))
    md_body = lines[subtitle_index + 1:]
    captions = [
        "可执行控制论的四类运行时对象",
        "运行时机制收益的条件、证据与反例",
        "E01–E25 证据地图",
        "关键等式的确定性算术工具复核",
        "预注册、失败与独立复核索引",
        "术语表",
    ]
    table_no = 0
    current_h1 = ""
    for kind, payload in markdown_blocks(md_body):
        if kind == "heading1":
            current_h1 = payload
            h = doc.add_paragraph(style="Heading 1")
            add_inline(h, payload, size=15)
            if payload == "摘要":
                h.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if payload == "参考文献" or payload.startswith("附录"):
                h.paragraph_format.page_break_before = True
            for run in h.runs:
                set_run_font(run, east="黑体", latin="Arial", size=15, bold=True)
            continue
        if kind == "heading2":
            h = doc.add_paragraph(style="Heading 2")
            add_inline(h, payload, size=13)
            for run in h.runs:
                set_run_font(run, east="黑体", latin="Arial", size=13, bold=True)
            continue
        if kind == "table":
            table_no += 1
            caption = captions[table_no - 1] if table_no <= len(captions) else "补充表"
            add_table(doc, payload, caption=caption, table_no=table_no)
            continue
        if kind == "code":
            for code_line in payload:
                add_code_line(doc, code_line)
            # A little breathing room after a code block.
            spacer = doc.add_paragraph(style="Normal")
            spacer.paragraph_format.space_before = Pt(0)
            spacer.paragraph_format.space_after = Pt(0)
            spacer.paragraph_format.line_spacing = 1.0
            continue
        # Paragraph.
        if current_h1 == "参考文献" and re.match(r"^\[\d+\]", payload):
            p = doc.add_paragraph(style="ReferenceText")
            add_inline(p, payload, size=10.5)
        else:
            p = add_body_paragraph(doc, payload)
            # Keep keywords label visually compact on its line (still body text).
            if payload.startswith("**关键词：**"):
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(8)

    doc.save(OUT_PATH)
    print(f"WROTE {OUT_PATH}")
    print(f"COVER body_han={body_han} abstract_han={abstract_han} keyword_count={keyword_count}")


if __name__ == "__main__":
    main()
