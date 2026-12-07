# -*- coding: utf-8 -*-
import json
import re
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(r"F:\雅思2026")
SRC = [
    ROOT / "拼写本" / "_mid_1200.txt",
    ROOT / "拼写本" / "_mid_1200_b.txt",
    ROOT / "拼写本" / "_mid_1200_c.txt",
]
OUT = ROOT / "中高难度词汇30天.xlsx"
HTML = ROOT / "雅思拼写本.html"
PLAN = ROOT / "30天口语与词汇计划.md"


def load_rows():
    days = []
    theme = None
    bucket = []
    for path in SRC:
        for raw in path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line:
                continue
            if line.startswith("#"):
                if theme is not None:
                    days.append((theme, bucket))
                theme = line[1:].strip()
                bucket = []
                continue
            parts = line.split("|")
            if len(parts) != 4:
                raise SystemExit(f"格式不对: {line}")
            bucket.append(tuple(p.strip() for p in parts))
    if theme is not None:
        days.append((theme, bucket))
    return days


def existing_words():
    text = HTML.read_text(encoding="utf-8")
    i = text.find("const DAYS = ")
    j = text.find(";\n", i)
    data = json.loads(text[i + len("const DAYS = "):j])
    return {w["en"].lower().strip() for d in data for w in d["words"]}


def plan_words():
    text = PLAN.read_text(encoding="utf-8")
    found = set()
    for line in text.splitlines():
        m = re.match(r"\d+\.\s+([^｜|]+)", line)
        if m:
            found.add(m.group(1).strip().lower())
    return found


def main():
    days = load_rows()
    if len(days) != 30:
        raise SystemExit(f"天数是 {len(days)}，不是 30")
    bad = [(i + 1, theme, len(rows)) for i, (theme, rows) in enumerate(days) if len(rows) != 40]
    if bad:
        raise SystemExit("每天不是 40 个: " + str(bad))
    seen = {}
    dups = []
    for theme, rows in days:
        for en, pos, zh, ex in rows:
            key = en.lower()
            if key in seen:
                dups.append((en, seen[key], theme))
            else:
                seen[key] = theme
            if en.lower() not in ex.lower() and en.lower().replace("-", " ") not in ex.lower():
                # allow DNA exact and phrasal words already required in sentence
                if en.lower() not in ex.lower():
                    print("例句没带原词:", en, "|", ex)
    old = existing_words()
    plan = plan_words()
    hit_old = sorted(set(seen) & old)
    hit_plan = sorted(set(seen) & plan)
    if dups or hit_old or hit_plan:
        print("内部重复", dups)
        print("撞上拼写本", hit_old)
        print("撞上30天计划", hit_plan)
        raise SystemExit(1)

    wb = Workbook()
    ws = wb.active
    ws.title = "30天40词"
    headers = ["天", "主题", "序号", "单词", "词性", "中文", "例句"]
    header_font = Font(name="微软雅黑", bold=True, color="FFFFFF", size=12)
    header_fill = PatternFill("solid", fgColor="1F4E79")
    body_font = Font(name="微软雅黑", size=12)
    theme_fill = PatternFill("solid", fgColor="F7F1E8")
    alt_fill = PatternFill("solid", fgColor="FFFDF8")
    thin = Border(
        left=Side(style="thin", color="E6D8C8"),
        right=Side(style="thin", color="E6D8C8"),
        top=Side(style="thin", color="E6D8C8"),
        bottom=Side(style="thin", color="E6D8C8"),
    )
    wrap = Alignment(vertical="center", wrap_text=True)
    center = Alignment(vertical="center", horizontal="center", wrap_text=True)
    for col, name in enumerate(headers, 1):
        cell = ws.cell(1, col, name)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center
    row_i = 2
    for day_n, (theme, rows) in enumerate(days, 1):
        for n, (en, pos, zh, ex) in enumerate(rows, 1):
            values = [day_n, theme, n, en, pos, zh, ex]
            fill = theme_fill if day_n % 2 else alt_fill
            for col, value in enumerate(values, 1):
                cell = ws.cell(row_i, col, value)
                cell.font = body_font
                cell.fill = fill
                cell.border = thin
                cell.alignment = center if col in (1, 3, 5) else wrap
            ws.row_dimensions[row_i].height = 32
            row_i += 1
    widths = [8, 16, 8, 22, 10, 22, 62]
    for i, width in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.auto_filter.ref = f"A1:G{row_i - 1}"
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:G{row_i - 1}"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.horizontalCentered = True
    ws.sheet_view.zoomScale = 120
    ws.page_setup.horizontalCentered = True
    ws.print_options.horizontalCentered = True
    ws.sheet_view.view = "normal"
    ws.oddHeader.center.text = ""
    ws.oddHeader.left.text = "中高难度词汇  30天 × 40"
    ws.oddFooter.right.text = "第 &P 页"
    ws.print_title_rows = "1:1"
    ws.page_margins.left = 0.4
    ws.page_margins.right = 0.4
    ws.page_margins.top = 0.6
    ws.page_margins.bottom = 0.6

    note = wb.create_sheet("说明", 0)
    note.sheet_view.showGridLines = False
    note.sheet_view.zoomScale = 130
    note.column_dimensions["A"].width = 28
    note.column_dimensions["B"].width = 78
    title_font = Font(name="微软雅黑", bold=True, size=18, color="1F4E79")
    label_font = Font(name="微软雅黑", bold=True, size=12, color="1F4E79")
    text_font = Font(name="微软雅黑", size=12)
    note["A1"] = "中高难度词汇"
    note["A1"].font = title_font
    note.merge_cells("A1:B1")
    lines = [
        ("份量", "30 天，每天 40 个，一共 1200 个。"),
        ("难度", "中高。比口语计划里的日常词难，比拼写本里已有的学术词好用。"),
        ("不重复", "已避开现在背单词网页里的 1200 个词，也避开 30 天口语计划里的词。"),
        ("放哪", "先看这一份。确认以后再接到背单词后面，现在还没放进网页。"),
        ("怎么看", "打开「30天40词」。可以按天筛选。单词、词性、中文、例句在同一行。"),
    ]
    for i, (label, text) in enumerate(lines, 3):
        note.cell(i, 1, label).font = label_font
        note.cell(i, 2, text).font = text_font
        note.cell(i, 2).alignment = Alignment(wrap_text=True, vertical="center")
        note.row_dimensions[i].height = 28
    note.row_dimensions[1].height = 32
    note.page_setup.orientation = "landscape"
    note.page_setup.fitToPage = True
    note.page_setup.fitToWidth = 1
    note.page_setup.fitToHeight = 1
    note.sheet_properties.pageSetUpPr.fitToPage = True
    note.print_area = "A1:B7"
    note.page_setup.horizontalCentered = True

    wb.save(OUT)
    print("OK", OUT, "rows", row_i - 2, "days", len(days))


if __name__ == "__main__":
    main()
