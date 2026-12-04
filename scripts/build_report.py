# -*- coding: utf-8 -*-
"""
Build the resume-screening report as a DOCX file.

Usage:
    python3 build_report.py report-data.json output.docx

The input JSON follows the schema in references/report-template.md.
The overall score is computed here (mean of numeric dimension scores,
rounded to 1 decimal) whenever a card provides scores but no overall,
so the number is deterministic and identical across runs.
"""
import json
import sys

from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH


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


def add_table(doc, headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    for i, htxt in enumerate(headers):
        cell = t.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(str(htxt))
        run.bold = True
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = str(val)
    return t


def para(doc, text, bold=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    return p


def build(data, out_path):
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Microsoft YaHei"
    style.font.size = Pt(10.5)

    title = doc.add_heading("简历评估报告", level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    add_table(doc, ["项目", "内容"], [
        ["评估岗位", data.get("role", "")],
        ["岗位硬门槛", data.get("hard_gates", "")],
        ["评估日期", data.get("date", "")],
        ["评估对象", data.get("batch", "")],
        ["评估方法", "逐份通读原始简历；先过硬门槛与时间线核查，再逐维评分（5 分制，每条附原文证据）；综合分 = 各维度均分（代码计算）"],
    ])

    cards = data.get("cards", [])
    by_name = {}
    for card in cards:
        scores = card.get("scores", [])
        overall = card.get("overall") or compute_overall(scores)
        card["_overall"] = overall
        card["_tier"] = card.get("tier") or tier_for(overall)
        by_name[card.get("name", "")] = card

    doc.add_heading("一、总览（HR 决策页）", level=1)
    para(doc, "档位口径：必面 ≥4.3｜值得面 4.0–4.2｜备选 3.6–3.9｜一般 <3.6｜不推荐 = 硬门槛未过或核心方向不对口。风险：高 = 诚信类疑点（时间线矛盾、数字无口径、超 12 个月未解释空窗）；中 = 薪资超限、空窗、匹配弱；低 = 无明显风险。")
    overview_rows = []
    for row in data.get("overview", []):
        card = by_name.get(row.get("name", ""), {})
        overview_rows.append([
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
        ])
    add_table(doc,
              ["排名", "候选人", "方向", "年限", "婚姻状况", "综合分", "档位", "风险", "工作稳定性（结论·依据）", "建议动作"],
              overview_rows)
    for line in data.get("conclusions", []):
        para(doc, line)

    doc.add_heading("二、候选人卡（每人一张，只保留决策必需信息）", level=1)
    for card in cards:
        name = card.get("name", "")
        heading = "{}｜{}｜{}｜综合 {}｜{}".format(
            name, card.get("direction", ""), card.get("years", ""),
            card.get("_overall", ""), card.get("_tier", ""))
        doc.add_heading(heading, level=2)

        gates = card.get("gates", [])
        if gates:
            para(doc, "HR 速览 — 硬门槛核对", bold=True)
            add_table(doc, ["硬门槛项", "结果", "依据"], gates)
        if card.get("risk_flags"):
            para(doc, "风险标记：" + card["risk_flags"])
        if card.get("action"):
            para(doc, "建议动作：" + card["action"])

        info = card.get("info", [])
        if info:
            para(doc, "基本信息", bold=True)
            add_table(doc, ["字段", "内容"], info)

        timeline = card.get("timeline", [])
        if timeline:
            para(doc, "时间线（按此表判定空窗与稳定性）", bold=True)
            add_table(doc, ["阶段", "起", "止", "时长"], timeline)
        for line in card.get("gaps", []):
            para(doc, "空窗：" + line)
        for line in card.get("timeline_notes", []):
            para(doc, "时间线核查：" + line)
        if card.get("stability"):
            para(doc, "稳定性评估：" + card["stability"])

        if card.get("conclusion"):
            para(doc, "结论：" + card["conclusion"])

        scores = card.get("scores", [])
        if scores:
            line = "｜".join("{} {}".format(d, s) for d, s in scores)
            para(doc, "维度评分：" + line)

        evidence = card.get("key_evidence", [])
        if evidence:
            para(doc, "关键证据（只列决定性的）", bold=True)
            for dim, quote in evidence:
                para(doc, "· {}：{}".format(dim, quote))

        for label, key in [("疑点", "doubts"), ("电话初筛待核", "phone_checklist"), ("面试必问", "interview_questions")]:
            items = card.get(key, [])
            if items:
                para(doc, label + "：" + "；".join(str(x) for x in items))

    summary = data.get("interview_summary", [])
    if summary:
        doc.add_heading("三、面试建议汇总", level=1)
        add_table(doc, ["候选人", "必问题目"], summary)
    for line in data.get("batch_notes", []):
        para(doc, line)

    para(doc, "注：本报告含候选人个人信息，仅限内部招聘使用。婚姻状况等个人情况只记录简历自述，不参与任何评分与推荐。报告只给建议，录用决定由 HR 与用人部门作出。")
    doc.save(out_path)


def main():
    if len(sys.argv) != 3:
        print("usage: python3 build_report.py report-data.json output.docx")
        return 1
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    build(data, sys.argv[2])
    print("saved:", sys.argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main())
