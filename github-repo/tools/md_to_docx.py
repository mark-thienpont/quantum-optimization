#!/usr/bin/env python3
"""
Markdown-to-DOCX Converter for the Quantum Optimization Report Series

Converts .md report files to professionally formatted .docx Word documents.

Usage:
    python md_to_docx.py input.md output.docx
    python md_to_docx.py --batch input_folder/ output_folder/

Features:
- Title page with author, date, scope
- Auto-generated Table of Contents (Word field)
- Professional heading hierarchy (Heading 1-4)
- Formatted terminology tables with shaded headers
- Properly formatted reference lists
- Page numbers in footer
- Bold/italic inline formatting
- Bullet and numbered lists
- Cross-cutting principle callouts

Requires: pip install python-docx
"""

import re
import sys
import os
import glob
from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml


# ─── Style Configuration ───────────────────────────────────────────────────

FONT_BODY = "Calibri"
FONT_HEADING = "Calibri"
COLOR_PRIMARY = RGBColor(0x1B, 0x3A, 0x5C)  # Dark navy
COLOR_SECONDARY = RGBColor(0x2E, 0x75, 0xB6)  # Medium blue
COLOR_ACCENT = RGBColor(0xD5, 0xE8, 0xF0)  # Light blue (table headers)
COLOR_BODY = RGBColor(0x33, 0x33, 0x33)  # Near-black for body text
FONT_SIZE_BODY = Pt(11)
FONT_SIZE_H1 = Pt(20)
FONT_SIZE_H2 = Pt(16)
FONT_SIZE_H3 = Pt(13)
FONT_SIZE_H4 = Pt(11.5)
FONT_SIZE_SMALL = Pt(9)


def setup_styles(doc):
    """Configure document styles for professional appearance."""
    style = doc.styles['Normal']
    font = style.font
    font.name = FONT_BODY
    font.size = FONT_SIZE_BODY
    font.color.rgb = COLOR_BODY
    pf = style.paragraph_format
    pf.space_after = Pt(6)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = 1.15

    for level, (size, color, bold) in enumerate([
        (FONT_SIZE_H1, COLOR_PRIMARY, True),
        (FONT_SIZE_H2, COLOR_PRIMARY, True),
        (FONT_SIZE_H3, COLOR_SECONDARY, True),
        (FONT_SIZE_H4, COLOR_SECONDARY, True),
    ], start=1):
        sname = f'Heading {level}'
        if sname in doc.styles:
            s = doc.styles[sname]
            s.font.name = FONT_HEADING
            s.font.size = size
            s.font.color.rgb = color
            s.font.bold = bold
            s.paragraph_format.space_before = Pt(18 if level <= 2 else 12)
            s.paragraph_format.space_after = Pt(6)
            s.paragraph_format.keep_with_next = True


def add_page_number(doc):
    """Add page numbers to footer."""
    section = doc.sections[0]
    footer = section.footer
    footer.is_linked_to_previous = False
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.font.size = FONT_SIZE_SMALL
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
    # Add PAGE field
    fld_char_begin = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
    run._r.append(fld_char_begin)
    instr = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
    run._r.append(instr)
    fld_char_end = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
    run._r.append(fld_char_end)


def add_toc(doc):
    """Add a Table of Contents field (updates when opened in Word)."""
    p = doc.add_paragraph()
    p.style = doc.styles['Heading 1']
    p.add_run("Table of Contents")

    p2 = doc.add_paragraph()
    run = p2.add_run()
    fld_char = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
    run._r.append(fld_char)
    instr = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText>')
    run._r.append(instr)
    fld_char2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="separate"/>')
    run._r.append(fld_char2)
    run2 = p2.add_run("[Right-click → Update Field to generate TOC]")
    run2.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
    run2.font.italic = True
    fld_char3 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
    run2._r.append(fld_char3)

    doc.add_page_break()


def add_formatted_run(paragraph, text):
    """Add text with bold/italic markdown formatting to a paragraph."""
    # Process bold+italic, bold, italic, and citation patterns
    pattern = r'(\*\*\*(.+?)\*\*\*|\*\*(.+?)\*\*|\*(.+?)\*|\[(\d[\d,\s\-:]*)\])'
    last_end = 0
    for m in re.finditer(pattern, text):
        # Add text before match
        if m.start() > last_end:
            run = paragraph.add_run(text[last_end:m.start()])
            run.font.size = FONT_SIZE_BODY
        if m.group(2):  # bold+italic
            run = paragraph.add_run(m.group(2))
            run.bold = True
            run.italic = True
            run.font.size = FONT_SIZE_BODY
        elif m.group(3):  # bold
            run = paragraph.add_run(m.group(3))
            run.bold = True
            run.font.size = FONT_SIZE_BODY
        elif m.group(4):  # italic
            run = paragraph.add_run(m.group(4))
            run.italic = True
            run.font.size = FONT_SIZE_BODY
        elif m.group(5):  # citation [N]
            run = paragraph.add_run(f'[{m.group(5)}]')
            run.font.size = Pt(9)
            run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
        last_end = m.end()
    if last_end < len(text):
        run = paragraph.add_run(text[last_end:])
        run.font.size = FONT_SIZE_BODY


def parse_md_table(lines):
    """Parse markdown table lines into header and rows."""
    rows = []
    for line in lines:
        line = line.strip()
        if line.startswith('|') and not re.match(r'^\|[\s\-:|]+\|$', line):
            cells = [c.strip() for c in line.split('|')[1:-1]]
            rows.append(cells)
    if len(rows) < 2:
        return None, None
    return rows[0], rows[1:]


def add_table(doc, header, rows):
    """Add a formatted table to the document."""
    if not header or not rows:
        return
    ncols = len(header)
    table = doc.add_table(rows=1 + len(rows), cols=ncols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    for i, h in enumerate(header):
        cell = table.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        run = p.add_run(re.sub(r'\*\*(.+?)\*\*', r'\1', h))
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        # Shade header
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="1B3A5C" w:val="clear"/>')
        cell._tc.get_or_add_tcPr().append(shading)

    # Data rows
    for ri, row in enumerate(rows):
        for ci, cell_text in enumerate(row):
            if ci < ncols:
                cell = table.rows[ri + 1].cells[ci]
                cell.text = ''
                p = cell.paragraphs[0]
                # Strip markdown bold from cell text
                cleaned = re.sub(r'\*\*(.+?)\*\*', r'\1', cell_text)
                add_formatted_run(p, cleaned)
                p.paragraph_format.space_after = Pt(2)
                # Alternate row shading
                if ri % 2 == 0:
                    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F2F7FA" w:val="clear"/>')
                    cell._tc.get_or_add_tcPr().append(shading)

    doc.add_paragraph()  # spacing after table


def convert_md_to_docx(md_path, docx_path):
    """Convert a markdown report to a formatted Word document."""
    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    doc = Document()
    setup_styles(doc)

    # Page setup
    section = doc.sections[0]
    section.page_width = Cm(21)  # A4
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)

    add_page_number(doc)

    # ── Parse metadata from first lines ──
    title = ""
    subtitle = ""
    author = ""
    date_str = ""
    scope = ""

    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if line.startswith('# '):
            title = line[2:].strip()
        elif line.startswith('**Quantum & Classical'):
            subtitle = line.replace('**', '').strip()
        elif line.startswith('**Author:**'):
            author = line.replace('**Author:**', '').strip()
        elif line.startswith('**Date:**'):
            date_str = line.replace('**Date:**', '').strip()
        elif line.startswith('**Scope:**'):
            scope = line.replace('**Scope:**', '').strip()
        elif line.startswith('## ') or line.startswith('---'):
            if title:
                break
        i += 1

    # ── Title page ──
    for _ in range(4):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(title)
    run.font.size = Pt(28)
    run.font.color.rgb = COLOR_PRIMARY
    run.bold = True
    run.font.name = FONT_HEADING

    if subtitle:
        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run2 = p2.add_run(subtitle)
        run2.font.size = Pt(14)
        run2.font.color.rgb = COLOR_SECONDARY
        run2.font.name = FONT_HEADING

    doc.add_paragraph()

    # Horizontal rule
    p_rule = doc.add_paragraph()
    p_rule.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pPr = p_rule._p.get_or_add_pPr()
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="1" w:color="2E75B6"/></w:pBdr>')
    pPr.append(pBdr)

    doc.add_paragraph()

    if author:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(f"Author: {author}")
        run.font.size = Pt(12)
        run.font.color.rgb = COLOR_BODY

    if date_str:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(date_str)
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    if scope:
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(scope)
        run.font.size = Pt(10)
        run.font.italic = True
        run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    doc.add_page_break()

    # ── Table of Contents ──
    add_toc(doc)

    # ── Process body ──
    # Skip to first ## heading
    body_start = 0
    for idx, line in enumerate(lines):
        if line.strip().startswith('## ') and idx > 0:
            body_start = idx
            break

    in_table = False
    table_lines = []
    in_reference_list = False
    skip_toc_section = False

    idx = body_start
    while idx < len(lines):
        line = lines[idx].rstrip()

        # Skip the markdown TOC section
        if line.strip() == '## Table of Contents':
            skip_toc_section = True
            idx += 1
            continue
        if skip_toc_section:
            if line.startswith('## ') or line.startswith('---'):
                skip_toc_section = False
                if line.startswith('---'):
                    idx += 1
                    continue
            else:
                idx += 1
                continue

        # Horizontal rules → page break before major sections
        if line.strip() == '---':
            idx += 1
            continue

        # Table detection
        if line.strip().startswith('|'):
            if not in_table:
                in_table = True
                table_lines = []
            table_lines.append(line)
            idx += 1
            continue
        elif in_table:
            header, rows = parse_md_table(table_lines)
            if header:
                add_table(doc, header, rows)
            in_table = False
            table_lines = []
            # Don't increment — process current line

        # Headings
        if line.startswith('#### '):
            text = line[5:].strip()
            p = doc.add_paragraph(style='Heading 4')
            add_formatted_run(p, text)
            idx += 1
            continue
        if line.startswith('### '):
            text = line[4:].strip()
            p = doc.add_paragraph(style='Heading 3')
            add_formatted_run(p, text)
            idx += 1
            continue
        if line.startswith('## '):
            text = line[3:].strip()
            if text == 'Reference List':
                in_reference_list = True
                doc.add_page_break()
            p = doc.add_paragraph(style='Heading 2' if not text.startswith('Main Text') else 'Heading 1')
            add_formatted_run(p, text)
            idx += 1
            continue

        # Reference entries [N]
        if in_reference_list and re.match(r'^\[\d+\]', line.strip()):
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.left_indent = Cm(1)
            p.paragraph_format.first_line_indent = Cm(-1)
            # Split reference number from text
            m = re.match(r'^(\[\d+\])\s*(.*)', line.strip())
            if m:
                run_num = p.add_run(m.group(1) + ' ')
                run_num.font.size = Pt(9)
                run_num.bold = True
                run_num.font.color.rgb = COLOR_SECONDARY
                run_text = p.add_run(m.group(2))
                run_text.font.size = Pt(9)
                run_text.font.color.rgb = COLOR_BODY
            idx += 1
            continue

        # Bullet lists
        if line.strip().startswith('- ') or line.strip().startswith('* '):
            text = re.sub(r'^[\s]*[-*]\s+', '', line)
            p = doc.add_paragraph(style='List Bullet')
            add_formatted_run(p, text)
            idx += 1
            continue

        # Numbered lists
        m_num = re.match(r'^\s*(\d+)\.\s+(.*)', line)
        if m_num:
            p = doc.add_paragraph(style='List Number')
            add_formatted_run(p, m_num.group(2))
            idx += 1
            continue

        # Italic-only lines (end-of-doc notes)
        if line.strip().startswith('*') and line.strip().endswith('*') and not line.strip().startswith('**'):
            text = line.strip()[1:-1]
            p = doc.add_paragraph()
            run = p.add_run(text)
            run.italic = True
            run.font.size = FONT_SIZE_SMALL
            run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
            idx += 1
            continue

        # Empty lines
        if not line.strip():
            idx += 1
            continue

        # Regular paragraphs
        p = doc.add_paragraph()
        add_formatted_run(p, line)
        idx += 1

    # Flush any remaining table
    if in_table and table_lines:
        header, rows = parse_md_table(table_lines)
        if header:
            add_table(doc, header, rows)

    doc.save(docx_path)
    print(f"✓ Converted: {md_path} → {docx_path}")


def batch_convert(input_dir, output_dir):
    """Convert all .md files in a directory to .docx."""
    os.makedirs(output_dir, exist_ok=True)
    md_files = sorted(glob.glob(os.path.join(input_dir, '*.md')))
    if not md_files:
        print(f"No .md files found in {input_dir}")
        return
    for md_file in md_files:
        basename = Path(md_file).stem + '.docx'
        docx_path = os.path.join(output_dir, basename)
        try:
            convert_md_to_docx(md_file, docx_path)
        except Exception as e:
            print(f"✗ Error converting {md_file}: {e}")


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--batch':
        # Batch mode: convert all .md in a folder
        batch_convert(sys.argv[2], sys.argv[2])  # output to same folder
    elif len(sys.argv) == 4 and sys.argv[1] == '--batch':
        batch_convert(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 3:
        convert_md_to_docx(sys.argv[1], sys.argv[2])
    else:
        print("Usage:")
        print("  python md_to_docx.py input.md output.docx")
        print("  python md_to_docx.py --batch input_folder/ [output_folder/]")
