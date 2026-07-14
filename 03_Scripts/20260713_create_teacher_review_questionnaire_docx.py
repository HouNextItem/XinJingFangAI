from pathlib import Path
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


PROJECT_DIR = Path(r"E:\33546\project\Workspace\Project_005_PsychologyAgent")
SOURCE = PROJECT_DIR / "04_Outputs" / "20260713_XinJingFangAI_Respondent_Questionnaire_v1.1.md"
OUTPUT = PROJECT_DIR / "04_Outputs" / "20260713_XinJingFangAI_Teacher_Review_Questionnaire_v1.docx"


FONT_CN = "Microsoft YaHei"
FONT_EN = "Calibri"
INK = RGBColor(38, 31, 24)
MUTED = RGBColor(102, 96, 88)
BLUE = RGBColor(46, 116, 181)
LIGHT_FILL = "F4F6F9"
LINE = "D9E2F3"


def set_run_font(run, size=None, bold=None, color=None, italic=None):
    run.font.name = FONT_EN
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CN)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color


def set_paragraph_font(paragraph, size=11, color=INK):
    for run in paragraph.runs:
        set_run_font(run, size=size, color=color)


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_border(cell, color="DADCE0", sz="6"):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = tc_pr.first_child_found_in("w:tcBorders")
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tc_pr.append(borders)
    for edge in ("top", "left", "bottom", "right"):
        tag = "w:" + edge
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), sz)
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)


def set_table_width(table, widths_cm):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for row in table.rows:
        for idx, width in enumerate(widths_cm):
            cell = row.cells[idx]
            cell.width = Cm(width)


def normalize_markdown(md: str) -> list[str]:
    lines = md.splitlines()
    out = []
    skip_initial_likert_numbers = 0

    for line in lines:
        stripped = line.strip()

        if stripped == "所有 5 点李克特量表题的选项均为：":
            out.append("5 点李克特量表说明：1=非常不同意；2=比较不同意；3=不确定/一般；4=比较同意；5=非常同意。")
            skip_initial_likert_numbers = 5
            continue

        if skip_initial_likert_numbers > 0:
            if not stripped:
                continue
            if re.match(r"^[1-5]\.\s", stripped):
                skip_initial_likert_numbers -= 1
                continue
            skip_initial_likert_numbers = 0

        if "题型：5 点李克特量表题" in stripped:
            out.append(line)
            continue

        if stripped.startswith("选项：") and "非常不同意" in stripped and "非常同意" in stripped:
            out.append("   选项：1 / 2 / 3 / 4 / 5")
            continue

        out.append(line)

    return out


def style_document(doc: Document):
    section = doc.sections[0]
    section.page_width = Cm(21.59)
    section.page_height = Cm(27.94)
    section.top_margin = Cm(2.35)
    section.bottom_margin = Cm(2.25)
    section.left_margin = Cm(2.45)
    section.right_margin = Cm(2.45)
    section.header_distance = Cm(1.25)
    section.footer_distance = Cm(1.25)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = FONT_EN
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CN)
    normal.font.size = Pt(11)
    normal.font.color.rgb = INK
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.1

    for name, size, color, before, after in [
        ("Heading 1", 16, BLUE, 16, 8),
        ("Heading 2", 13, BLUE, 12, 6),
        ("Heading 3", 12, RGBColor(31, 77, 120), 8, 4),
    ]:
        style = styles[name]
        style.font.name = FONT_EN
        style._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CN)
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = color
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("心镜方AI预调研问卷（教师审阅版）")
    set_run_font(run, size=9, color=MUTED)


def add_meta_table(doc):
    table = doc.add_table(rows=4, cols=2)
    set_table_width(table, [3.2, 12.0])
    table.style = "Table Grid"
    rows = [
        ("文档用途", "提交老师审阅问卷结构、题项表述与发放前修改意见"),
        ("问卷对象", "大学生群体，预调研阶段预计 100-200 份，后续根据结果微调"),
        ("作答方式", "匿名填写；含单选、多选、填空、开放题和 5 点李克特量表题"),
        ("重要说明", "本问卷不作为医学诊断，也不能替代专业心理咨询或医疗服务"),
    ]
    for row, (label, value) in zip(table.rows, rows):
        row.cells[0].text = label
        row.cells[1].text = value
        for idx, cell in enumerate(row.cells):
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_border(cell)
            if idx == 0:
                set_cell_shading(cell, LIGHT_FILL)
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_after = Pt(0)
                for run in paragraph.runs:
                    set_run_font(run, size=10.5, bold=(idx == 0), color=INK if idx == 0 else MUTED)

    doc.add_paragraph()


def add_question_paragraph(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(3)
    match = re.match(r"^(\d+)\.\s*(.*)", text)
    if match:
        num_run = p.add_run(match.group(1) + ". ")
        set_run_font(num_run, size=11, bold=True, color=INK)
        body_run = p.add_run(match.group(2))
        set_run_font(body_run, size=11, color=INK)
    else:
        run = p.add_run(text)
        set_run_font(run, size=11, color=INK)


def add_indented_line(doc, text):
    stripped = text.strip()
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.55)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(stripped)
    if stripped.startswith("题型："):
        set_run_font(run, size=9.5, color=MUTED)
    elif stripped.startswith("选项："):
        set_run_font(run, size=10, color=RGBColor(70, 70, 70))
    elif stripped.startswith("填写说明："):
        set_run_font(run, size=9.5, color=MUTED, italic=True)
    else:
        set_run_font(run, size=10, color=MUTED)


def build_docx():
    doc = Document()
    style_document(doc)

    lines = normalize_markdown(SOURCE.read_text(encoding="utf-8"))

    # Title block
    title_text = lines[0].lstrip("# ").strip()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(title_text)
    set_run_font(run, size=20, bold=True, color=INK)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(16)
    run = p.add_run("教师审阅版 v1")
    set_run_font(run, size=11, color=MUTED)

    add_meta_table(doc)

    # Skip original H1 because it is already the document title.
    for raw_line in lines[1:]:
        line = raw_line.rstrip()
        stripped = line.strip()

        if not stripped:
            continue

        if stripped == "## 结束语":
            doc.add_page_break()

        if stripped.startswith("## "):
            doc.add_heading(stripped[3:].strip(), level=1)
        elif stripped.startswith("### "):
            doc.add_heading(stripped[4:].strip(), level=2)
        elif re.match(r"^\d+\.\s", stripped):
            add_question_paragraph(doc, stripped)
        elif stripped.startswith(("题型：", "选项：", "填写说明：")):
            add_indented_line(doc, stripped)
        else:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(6)
            run = p.add_run(stripped)
            set_run_font(run, size=11, color=INK)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build_docx()
