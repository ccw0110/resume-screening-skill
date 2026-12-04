# -*- coding: utf-8 -*-
"""
Build the resume-screening report as a styled XLSX workbook.

Usage:
    python3 build_report_xlsx.py report-data.json output.xlsx

Input JSON follows the schema in references/report-template.md (same data
as the DOCX builder). The overall score is computed here (mean of numeric
dimension scores, rounded to 1 decimal) whenever a card provides scores
but no overall, so the number is deterministic across runs.

Sheets: 总览 (decision page) / 候选人卡 (one block per candidate) / 面试汇总.
"""
import json
import math
import sys

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

DARK = "1F3864"
SUB = "D9E2F3"
WHITE = "FFFFFF"
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP_TOP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(wrap_text=True, vertical="center", horizontal="center")

TIER_FILL = {
    "必面": ("C6EFCE", "006100"),
    "值得面": ("E2EFDA", "375623"),
    "备选": ("FFEB9C", "9C6500"),
    "一般": ("F2F2F2", "595959"),
    "不推荐": ("FFC7CE", "9C0006"),
}
RISK_FILL = {
    "高": ("FFC7CE", "9C0006"),
    "中": ("FFEB9C", "9C6500"),
    "低": ("C6EFCE", "006100"),
}


def compute_overall(scores):
    vals = []
    for _dim, score in scores:
        try:
            vals.append(float(score))
        except (TypeError, ValueError):
            pass
    if not vals:
        return ""
    return round(sum(vals) / len(vals), 1)


def tier_for(overall):
    try:
        v = float(overall)
    except (TypeError, ValueError):
        return ""
    if v >= 4.3:
        return "必面"
    if v >= 4.0:
        return "值得面"
    if v >= 3.6:
        return "备选"
    return "一般"


def text_units(text):
    units = 0
    for ch in str(text):
        units += 2 if ord(ch) > 0x2E7F else 1
    return units


def row_height(text, col_units, base=15.0):
    lines = max(1, math.ceil(text_units(text) / max(col_units, 1)))
    return lines * base + 3


def style_header_row(ws, row, cols):
    for c in range(1, cols + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = PatternFill("solid", fgColor=DARK)
        cell.font = Font(name="Microsoft YaHei", size=11, bold=True, color=WHITE)
        cell.alignment = CENTER
        cell.border = BORDER


def build(data, out_path):
    wb = Workbook()

    cards = data.get("cards", [])
    by_name = {}
    for card in cards:
        scores = card.get("scores", [])
        overall = card.get("overall") or compute_overall(scores)
        card["_overall"] = overall
        card["_tier"] = card.get("tier") or tier_for(overall)
        by_name[card.get("name", "")] = card

    # ---------------- Sheet 1: overview ----------------
    ws = wb.active
    ws.title = "总览"
    widths = [7, 11, 15, 13, 10, 9, 10, 8, 56, 46]
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0

    ws.merge_cells("A1:J1")
    c = ws["A1"]
    c.value = "简历评估报告"
    c.font = Font(name="Microsoft YaHei", size=16, bold=True, color=DARK)
    c.alignment = Alignment(vertical="center")
    ws.row_dimensions[1].height = 28

    meta = [
        ("评估岗位", data.get("role", "")),
        ("岗位硬门槛", data.get("hard_gates", "")),
        ("评估日期", data.get("date", "")),
        ("评估对象", data.get("batch", "")),
        ("评估方法", "逐份通读原始简历；先过硬门槛与时间线核查，再逐维评分（5 分制，每条附原文证据）；综合分 = 各维度均分（代码计算）"),
    ]
    r = 2
    for label, value in meta:
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
        lc = ws.cell(row=r, column=1)
        lc.value = label
        lc.font = Font(name="Microsoft YaHei", size=10.5, bold=True)
        lc.fill = PatternFill("solid", fgColor=SUB)
        lc.alignment = WRAP_TOP
        lc.border = BORDER
        ws.cell(row=r, column=2).border = BORDER
        ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=10)
        vc = ws.cell(row=r, column=3)
        vc.value = value
        vc.font = Font(name="Microsoft YaHei", size=10.5)
        vc.alignment = WRAP_TOP
        vc.border = BORDER
        ws.row_dimensions[r].height = row_height(value, 150)
        r += 1

    r += 1
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=10)
    note = ws.cell(row=r, column=1)
    note.value = "档位口径：必面 ≥4.3｜值得面 4.0–4.2｜备选 3.6–3.9｜一般 <3.6｜不推荐 = 硬门槛未过或核心方向不对口。风险：高 = 诚信类疑点（时间线矛盾、数字无口径、超 12 个月未解释空窗）；中 = 薪资超限、空窗、匹配弱；低 = 无明显风险。"
    note.font = Font(name="Microsoft YaHei", size=10, italic=True, color="404040")
    note.alignment = WRAP_TOP
    ws.row_dimensions[r].height = 30
    r += 1

    header_row = r
    headers = ["排名", "候选人", "方向", "年限", "婚姻状况", "综合分", "档位", "风险", "工作稳定性（结论·依据）", "建议动作"]
    for i, htxt in enumerate(headers, start=1):
        ws.cell(row=r, column=i).value = htxt
    style_header_row(ws, r, len(headers))
    ws.row_dimensions[r].height = 22
    r += 1

    for row in data.get("overview", []):
        card = by_name.get(row.get("name", ""), {})
        values = [
            row.get("rank", ""),
            row.get("name", ""),
            row.get("direction", ""),
            row.get("years", ""),
            row.get("marital", "未提及"),
            row.get("overall", card.get("_overall", "")),
            row.get("tier", card.get("_tier", "")),
            row.get("risk", ""),
            row.get("stability", ""),
            row.get("action", ""),
        ]
        height = 15.0
        for i, val in enumerate(values, start=1):
            cell = ws.cell(row=r, column=i)
            cell.value = val
            cell.font = Font(name="Microsoft YaHei", size=10.5)
            cell.alignment = WRAP_TOP
            cell.border = BORDER
            height = max(height, row_height(val, widths[i - 1] - 1))
        tier = str(values[6])
        if tier in TIER_FILL:
            fill, color = TIER_FILL[tier]
            cell = ws.cell(row=r, column=7)
            cell.fill = PatternFill("solid", fgColor=fill)
            cell.font = Font(name="Microsoft YaHei", size=10.5, bold=True, color=color)
        risk = str(values[7])
        if risk in RISK_FILL:
            fill, color = RISK_FILL[risk]
            cell = ws.cell(row=r, column=8)
            cell.fill = PatternFill("solid", fgColor=fill)
            cell.font = Font(name="Microsoft YaHei", size=10.5, bold=True, color=color)
        ws.row_dimensions[r].height = height
        r += 1

    ws.freeze_panes = ws.cell(row=header_row + 1, column=1).coordinate

    r += 1
    for line in data.get("conclusions", []):
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=10)
        cc = ws.cell(row=r, column=1)
        cc.value = line
        cc.font = Font(name="Microsoft YaHei", size=10.5)
        cc.alignment = WRAP_TOP
        ws.row_dimensions[r].height = row_height(line, 180)
        r += 1

    # ---------------- Sheet 2: candidate cards ----------------
    ws2 = wb.create_sheet("候选人卡")
    ws2.column_dimensions["A"].width = 24
    ws2.column_dimensions["B"].width = 12
    for col in "CDEF":
        ws2.column_dimensions[col].width = 34
    ws2.sheet_properties.pageSetUpPr.fitToPage = True
    ws2.page_setup.orientation = "portrait"
    ws2.page_setup.paperSize = ws2.PAPERSIZE_A4
    ws2.page_setup.fitToWidth = 1
    ws2.page_setup.fitToHeight = 0

    r = 1

    def section_label(text):
        nonlocal r
        ws2.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        cc = ws2.cell(row=r, column=1)
        cc.value = text
        cc.font = Font(name="Microsoft YaHei", size=10.5, bold=True, color=DARK)
        cc.fill = PatternFill("solid", fgColor=SUB)
        cc.alignment = Alignment(vertical="center")
        ws2.row_dimensions[r].height = 20
        r += 1

    def kv(label, value, height_units=130):
        nonlocal r
        lc = ws2.cell(row=r, column=1)
        lc.value = label
        lc.font = Font(name="Microsoft YaHei", size=10.5, bold=True)
        lc.alignment = WRAP_TOP
        lc.border = BORDER
        ws2.merge_cells(start_row=r, start_column=2, end_row=r, end_column=6)
        vc = ws2.cell(row=r, column=2)
        vc.value = value
        vc.font = Font(name="Microsoft YaHei", size=10.5)
        vc.alignment = WRAP_TOP
        vc.border = BORDER
        ws2.row_dimensions[r].height = row_height(value, height_units)
        r += 1

    def mini_header(cols_values):
        nonlocal r
        for col, val in cols_values:
            cc = ws2.cell(row=r, column=col)
            cc.value = val
            cc.font = Font(name="Microsoft YaHei", size=10.5, bold=True, color=WHITE)
            cc.fill = PatternFill("solid", fgColor=DARK)
            cc.alignment = CENTER
            cc.border = BORDER
        ws2.row_dimensions[r].height = 20
        r += 1

    for card in cards:
        ws2.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        cc = ws2.cell(row=r, column=1)
        cc.value = "{}｜{}｜{}｜综合 {}｜{}".format(
            card.get("name", ""), card.get("direction", ""), card.get("years", ""),
            card.get("_overall", ""), card.get("_tier", ""))
        cc.font = Font(name="Microsoft YaHei", size=13, bold=True, color=WHITE)
        cc.fill = PatternFill("solid", fgColor=DARK)
        cc.alignment = Alignment(vertical="center")
        ws2.row_dimensions[r].height = 26
        r += 1

        gates = card.get("gates", [])
        if gates:
            section_label("HR 速览 — 硬门槛核对")
            mini_header([(1, "硬门槛项"), (2, "结果"), (3, "依据")])
            ws2.merge_cells(start_row=r - 1, start_column=3, end_row=r - 1, end_column=6)
            for gate, result, basis in gates:
                c1 = ws2.cell(row=r, column=1)
                c1.value = gate
                c1.font = Font(name="Microsoft YaHei", size=10.5)
                c1.alignment = WRAP_TOP
                c1.border = BORDER
                c2 = ws2.cell(row=r, column=2)
                c2.value = result
                c2.font = Font(name="Microsoft YaHei", size=10.5)
                c2.alignment = CENTER
                c2.border = BORDER
                ws2.merge_cells(start_row=r, start_column=3, end_row=r, end_column=6)
                c3 = ws2.cell(row=r, column=3)
                c3.value = basis
                c3.font = Font(name="Microsoft YaHei", size=10.5)
                c3.alignment = WRAP_TOP
                c3.border = BORDER
                ws2.row_dimensions[r].height = row_height(basis, 130)
                r += 1
        if card.get("risk_flags"):
            kv("风险标记", card["risk_flags"])
        if card.get("action"):
            kv("建议动作", card["action"])

        info = card.get("info", [])
        if info:
            section_label("基本信息")
            for field, value in info:
                kv(field, value)

        timeline = card.get("timeline", [])
        if timeline:
            section_label("时间线（按此表判定空窗与稳定性）")
            mini_header([(1, "阶段"), (3, "起"), (4, "止"), (5, "时长")])
            ws2.merge_cells(start_row=r - 1, start_column=1, end_row=r - 1, end_column=2)
            ws2.merge_cells(start_row=r - 1, start_column=5, end_row=r - 1, end_column=6)
            for seg, start, end, dur in timeline:
                ws2.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
                c1 = ws2.cell(row=r, column=1)
                c1.value = seg
                c1.font = Font(name="Microsoft YaHei", size=10.5)
                c1.alignment = WRAP_TOP
                c1.border = BORDER
                ws2.cell(row=r, column=2).border = BORDER
                for col, val in [(3, start), (4, end)]:
                    cx = ws2.cell(row=r, column=col)
                    cx.value = val
                    cx.font = Font(name="Microsoft YaHei", size=10.5)
                    cx.alignment = CENTER
                    cx.border = BORDER
                ws2.merge_cells(start_row=r, start_column=5, end_row=r, end_column=6)
                c5 = ws2.cell(row=r, column=5)
                c5.value = dur
                c5.font = Font(name="Microsoft YaHei", size=10.5)
                c5.alignment = WRAP_TOP
                c5.border = BORDER
                ws2.row_dimensions[r].height = row_height(seg, 34)
                r += 1
        for line in card.get("gaps", []):
            kv("空窗", line)
        for line in card.get("timeline_notes", []):
            kv("时间线核查", line)
        if card.get("stability"):
            kv("稳定性评估", card["stability"])
        if card.get("conclusion"):
            kv("结论", card["conclusion"])

        scores = card.get("scores", [])
        if scores:
            kv("维度评分", "｜".join("{} {}".format(d, s) for d, s in scores))

        evidence = card.get("key_evidence", [])
        if evidence:
            section_label("关键证据（只列决定性的）")
            for dim, quote in evidence:
                kv(dim, quote)

        for label, key in [("疑点", "doubts"), ("电话初筛待核", "phone_checklist"), ("面试必问", "interview_questions")]:
            items = card.get(key, [])
            if items:
                kv(label, "；".join(str(x) for x in items))

        r += 1

    # ---------------- Sheet 3: interview summary ----------------
    ws3 = wb.create_sheet("面试汇总")
    ws3.column_dimensions["A"].width = 16
    ws3.column_dimensions["B"].width = 130
    ws3.sheet_properties.pageSetUpPr.fitToPage = True
    ws3.page_setup.orientation = "landscape"
    ws3.page_setup.paperSize = ws3.PAPERSIZE_A4
    ws3.page_setup.fitToWidth = 1
    ws3.page_setup.fitToHeight = 0
    ws3.cell(row=1, column=1).value = "候选人"
    ws3.cell(row=1, column=2).value = "必问题目"
    style_header_row(ws3, 1, 2)
    ws3.row_dimensions[1].height = 22
    r = 2
    for name, questions in data.get("interview_summary", []):
        c1 = ws3.cell(row=r, column=1)
        c1.value = name
        c1.font = Font(name="Microsoft YaHei", size=10.5)
        c1.alignment = WRAP_TOP
        c1.border = BORDER
        c2 = ws3.cell(row=r, column=2)
        c2.value = questions
        c2.font = Font(name="Microsoft YaHei", size=10.5)
        c2.alignment = WRAP_TOP
        c2.border = BORDER
        ws3.row_dimensions[r].height = row_height(questions, 125)
        r += 1
    r += 1
    for line in data.get("batch_notes", []):
        ws3.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
        cc = ws3.cell(row=r, column=1)
        cc.value = line
        cc.font = Font(name="Microsoft YaHei", size=10.5)
        cc.alignment = WRAP_TOP
        ws3.row_dimensions[r].height = row_height(line, 140)
        r += 1
    ws3.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    cc = ws3.cell(row=r, column=1)
    cc.value = "注：本报告含候选人个人信息，仅限内部招聘使用。婚姻状况等个人情况只记录简历自述，不参与任何评分与推荐。报告只给建议，录用决定由 HR 与用人部门作出。"
    cc.font = Font(name="Microsoft YaHei", size=9.5, italic=True, color="595959")
    cc.alignment = WRAP_TOP

    wb.save(out_path)


def main():
    if len(sys.argv) != 3:
        print("usage: python3 build_report_xlsx.py report-data.json output.xlsx")
        return 1
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    build(data, sys.argv[2])
    print("saved:", sys.argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main())
