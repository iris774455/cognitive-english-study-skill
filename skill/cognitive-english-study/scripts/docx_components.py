#!/usr/bin/env python3
"""
Dual-Mode Word Document Components Library (`cognitive-english-study` v3)
Low-freedom deterministic Word styling engine aligned with the user's gold-standard
Ch12 handout (Mode A) and Landscape A4 6-column corpus list (Mode B).
"""
import os
import re
import subprocess
import tempfile
from pathlib import Path

import docx
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Pt, RGBColor

NAVY = "1E3A5F"
TEAL = "0F766E"
AMBER = "B45309"
CORAL = "C8553D"
TEXT_DARK = RGBColor(0x1F, 0x29, 0x37)
TEXT_MUTED = RGBColor(0x47, 0x55, 0x69)


def _detect_cjk_font() -> str:
    try:
        out = subprocess.check_output(
            ["fc-match", "-f", "%{family}", "Noto Sans CJK SC"], stderr=subprocess.DEVNULL
        ).decode().strip()
        if out and "noto" in out.lower():
            return "Noto Sans CJK SC"
    except Exception:
        pass
    if os.name == "nt":
        for path, name in [
            (r"C:\Windows\Fonts\NotoSansCJK-Regular.ttc", "Noto Sans CJK SC"),
            (r"C:\Windows\Fonts\msyh.ttc", "Microsoft YaHei"),
            (r"C:\Windows\Fonts\simhei.ttf", "SimHei"),
        ]:
            if os.path.exists(path):
                return name
        return "Microsoft YaHei"
    if os.path.exists("/System/Library/Fonts/PingFang.ttc"):
        return "PingFang SC"
    return "Noto Sans CJK SC"


CJK_FONT = _detect_cjk_font()


def _set_rfonts(rPr, font_name=CJK_FONT):
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
        rFonts.set(qn(f"w:{attr}"), font_name)


def _style_run(run, font_size_pt=None, bold=None, italic=None, color_rgb=None, font_name=CJK_FONT):
    run.font.name = font_name
    _set_rfonts(run._r.get_or_add_rPr(), font_name)
    if font_size_pt is not None:
        run.font.size = Pt(font_size_pt)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if color_rgb is not None:
        run.font.color.rgb = color_rgb
    return run


def _strip_inline_md(text: str) -> str:
    return re.sub(r"\*\*([^*]+)\*\*", r"\1", text).replace("`", "").replace("$$", "")


def _set_cell_bg(cell, hex_color):
    cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>'))


def _set_cell_margins(cell, top=80, bottom=80, left=130, right=130):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def _set_card_borders(table, accent_hex, border_hex="E2E8F0"):
    tblPr = table._tbl.tblPr
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{accent_hex}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'</w:tblBorders>'
    ))


def _usable_width_in(doc, fallback=6.55):
    """Compute usable page body width in inches from the active section orientation and margins."""
    try:
        sec = doc.sections[0]
        w_in = sec.page_width.inches - sec.left_margin.inches - sec.right_margin.inches
        return round(max(w_in, 3.0), 2)
    except Exception:
        return fallback


def _add_spacer(doc, pts=5, keep_with_next=False):
    """Mandatory separating <w:p> after every table so Word never merges adjacent tables."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(pts)
    if keep_with_next:
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run("")
        _style_run(r, font_size_pt=1)
    return p


def add_rich_runs(p, text, font_size=10.5, default_color=TEXT_DARK):
    """Render **bold**, `code`, and *italic* cleanly without leaking raw markdown or $$ tokens."""
    cleaned = text.replace("$$", "")
    tokens = re.split(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*\n]+\*)", cleaned)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = p.add_run(tok[2:-2].replace("`", ""))
            _style_run(r, font_size_pt=font_size, bold=True, color_rgb=RGBColor(0x1E, 0x3A, 0x5F))
        elif tok.startswith("`") and tok.endswith("`"):
            r = p.add_run(tok[1:-1])
            _style_run(r, font_size_pt=font_size, bold=True, color_rgb=RGBColor(0x0F, 0x76, 0x6E))
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            r = p.add_run(tok[1:-1])
            _style_run(r, font_size_pt=font_size, italic=True, color_rgb=default_color)
        else:
            r = p.add_run(tok)
            _style_run(r, font_size_pt=font_size, color_rgb=default_color)


def _setup_header_footer(sec, header_text, footer_left):
    sec.header.is_linked_to_previous = False
    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    _style_run(hp.add_run(_strip_inline_md(header_text)), font_size_pt=9.5, color_rgb=TEXT_MUTED)

    sec.footer.is_linked_to_previous = False
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    _style_run(fp.add_run(f"{_strip_inline_md(footer_left)}   |   第 "), font_size_pt=9.5, color_rgb=TEXT_MUTED)
    fp._p.append(parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>'))
    _style_run(fp.add_run(" 页 / 共 "), font_size_pt=9.5, color_rgb=TEXT_MUTED)
    fp._p.append(parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="NUMPAGES"/>'))
    _style_run(fp.add_run(" 页"), font_size_pt=9.5, color_rgb=TEXT_MUTED)


def init_mode_a_doc(header_text, footer_left):
    doc = docx.Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Inches(0.8)
    sec.bottom_margin = Inches(0.8)
    sec.left_margin = Inches(0.85)
    sec.right_margin = Inches(0.85)
    _setup_header_footer(sec, header_text, footer_left)
    doc.styles["Normal"].font.name = CJK_FONT
    _set_rfonts(doc.styles["Normal"]._element.get_or_add_rPr(), CJK_FONT)
    doc.styles["Normal"].font.size = Pt(11)
    doc.styles["Normal"].font.color.rgb = TEXT_DARK
    return doc


def init_mode_b_doc(header_text, footer_left):
    doc = docx.Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width = Cm(29.7)
    sec.page_height = Cm(21.0)
    sec.top_margin = Inches(0.65)
    sec.bottom_margin = Inches(0.65)
    sec.left_margin = Inches(0.65)
    sec.right_margin = Inches(0.65)
    _setup_header_footer(sec, header_text, footer_left)
    doc.styles["Normal"].font.name = CJK_FONT
    _set_rfonts(doc.styles["Normal"]._element.get_or_add_rPr(), CJK_FONT)
    doc.styles["Normal"].font.size = Pt(11)
    doc.styles["Normal"].font.color.rgb = TEXT_DARK
    return doc


def add_banner(doc, title, subtitle, bg_hex=NAVY, width_in=None):
    if width_in is None:
        width_in = _usable_width_in(doc)
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.rows[0].cells[0]
    cell.width = Inches(width_in)
    _set_cell_bg(cell, bg_hex)
    _set_cell_margins(cell, 130, 130, 180, 180)
    tbl.rows[0]._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    p1 = cell.paragraphs[0]
    p1.paragraph_format.space_after = Pt(4)
    _style_run(p1.add_run(_strip_inline_md(title)), font_size_pt=16, bold=True, color_rgb=RGBColor(0xFF, 0xFF, 0xFF))

    p2 = cell.add_paragraph()
    p2.paragraph_format.space_after = Pt(0)
    _style_run(p2.add_run(_strip_inline_md(subtitle)), font_size_pt=10, color_rgb=RGBColor(0xCB, 0xD5, 0xE1))
    _add_spacer(doc, 6)


def add_section_bar(doc, text, bg_hex="EBF3FA", accent_hex=NAVY, text_hex=NAVY, width_in=None):
    """Shaded left-accented section header paragraph that obeys keep_with_next across page breaks."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.left_indent = Inches(0.05)
    p.paragraph_format.keep_with_next = True
    pPr = p._p.get_or_add_pPr()
    pPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{bg_hex}"/>'))
    pPr.append(parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="4" w:color="{bg_hex}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="4" w:color="{bg_hex}"/>'
        f'<w:left w:val="single" w:sz="24" w:space="8" w:color="{accent_hex}"/>'
        f'<w:right w:val="single" w:sz="6" w:space="4" w:color="{bg_hex}"/>'
        f'</w:pBdr>'
    ))
    _style_run(p.add_run(_strip_inline_md(text)), font_size_pt=12, bold=True, color_rgb=RGBColor.from_string(text_hex))


def add_card_box(doc, title, lines, accent_hex=NAVY, fill_hex="F8FAFC", width_in=None):
    """Tinted structured card box (A1–A5, Step-by-Step, B2 Formula, Method Card, B4 Case, C4)."""
    if width_in is None:
        width_in = _usable_width_in(doc)
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.rows[0].cells[0]
    cell.width = Inches(width_in)
    _set_cell_bg(cell, fill_hex)
    _set_cell_margins(cell, 90, 90, 140, 140)
    _set_card_borders(tbl, accent_hex, "E2E8F0")
    tbl.rows[0]._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_after = Pt(4)
    _style_run(p0.add_run(_strip_inline_md(title)), font_size_pt=11, bold=True, color_rgb=RGBColor.from_string(accent_hex))

    for ln in lines:
        p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        add_rich_runs(p, ln, font_size=10.5)
    _add_spacer(doc, 5)


def add_micro_callout(doc, kind, text):
    """Compact single-line teaching anchor: 'tip' (✓), 'warn' (✗), or 'contrast' (↔)."""
    cfg = {
        "tip": ("✓ 提示｜", RGBColor(0x0F, 0x76, 0x6E)),
        "warn": ("✗ 易错｜", RGBColor(0xB9, 0x1C, 0x1C)),
        "contrast": ("↔ 对比｜", RGBColor(0x1E, 0x3A, 0x5F)),
    }
    prefix, col = cfg.get(kind, cfg["tip"])
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.12)
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    _style_run(p.add_run(prefix), font_size_pt=10.5, bold=True, color_rgb=col)
    add_rich_runs(p, text, font_size=10.5)


def add_figure_with_caption(doc, img_path, caption, width_in=None):
    if width_in is None:
        width_in = min(_usable_width_in(doc) - 0.15, 9.8)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(img_path), width=Inches(width_in))

    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(0)
    cap.paragraph_format.space_after = Pt(6)
    _style_run(cap.add_run(_strip_inline_md(caption)), font_size_pt=9.5, italic=True, color_rgb=TEXT_MUTED)


def add_styled_table(doc, headers, rows, col_widths_in, header_hex=NAVY):
    tbl = doc.add_table(rows=1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl._tbl.tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        f'</w:tblBorders>'
    ))
    hr = tbl.rows[0]
    hr._tr.get_or_add_trPr().append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    for idx, htxt in enumerate(headers):
        cell = hr.cells[idx]
        cell.width = Inches(col_widths_in[idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        _set_cell_bg(cell, header_hex)
        _set_cell_margins(cell, 70, 70, 90, 90)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        _style_run(p.add_run(_strip_inline_md(htxt)), font_size_pt=10, bold=True, color_rgb=RGBColor(0xFF, 0xFF, 0xFF))

    for r_idx, rvals in enumerate(rows):
        row = tbl.add_row()
        row._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        for c_idx, val in enumerate(rvals):
            cell = row.cells[c_idx]
            cell.width = Inches(col_widths_in[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            if r_idx % 2 == 1:
                _set_cell_bg(cell, "F8FAFC")
            _set_cell_margins(cell, 65, 65, 90, 90)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            add_rich_runs(p, val, font_size=10)
    _add_spacer(doc, 6)
