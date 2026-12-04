# resume-screening — 通用简历筛选 Skill

一个给 HR 用的通用简历筛选 Agent Skill：输入岗位 JD + 一批简历，输出一份可以直接拿去做约面决策的《简历评估报告》。

An HR resume-screening skill in the Agent Skills format: give it a job description and a batch of resumes, get back a decision-ready evaluation report.

## 它做什么

1. 先从 JD 定标：硬门槛（学历/年限/工作地/薪资预算/到岗）+ 评分维度 + 一票否决项，经确认后才开始筛。
2. 硬门槛与时间线核查先行：年限口径矛盾、"至今"项目重叠、空窗，先查再评分。
3. 逐维打分（5 分制），每条判断必须引用简历原文作证；简历没写的写「未提及」，不推测。
4. 工作稳定性单独评估：只依据可核事实（任职时长、跳槽频率、空窗、转型主线），并写明判定依据；信息不足记「待核」。
5. 输出一份精简的 Excel 报告（.xlsx，不是 Markdown）：「总览」页（排名/档位/风险/稳定性/建议动作，档位与风险带颜色标记）→「候选人卡」页（硬门槛核对/时间线表/稳定性/维度分数一行/关键证据≤4 条/疑点/电话清单/面试必问）→「面试汇总」页。综合分由打包内的脚本按维度均分计算，同一批简历多次运行结果一致；报告由 `scripts/build_report_xlsx.py`（openpyxl）渲染生成，另附 `build_report.py` 可按需出 DOCX 版。

设计原则：证据优先、简历判不了的（红线、表达逻辑、真实贡献占比等）一律标「待面试核」不硬打分；个人情况（如婚姻状况）只记录简历自述、永不参与评分与推荐；报告只给建议，录用决定永远由人做。

## 安装

本 Skill 遵循 Agent Skills 标准格式（SKILL.md + references/），可直接装入支持该格式的工具：

- Codex：解压后把 `resume-screening` 文件夹放进 `~/.codex/skills/`（全局）或项目内 `.codex/skills/`。
- Claude Code：放进 `~/.claude/skills/` 或项目内 `.claude/skills/`。
- 其他兼容 Agent Skills 的工具：放进其 skills 目录即可。

目录结构：

```
resume-screening/
├── SKILL.md                      # 主文件：工作流与硬规则
├── README.md
├── scripts/
│   ├── build_report_xlsx.py      # 把报告数据 JSON 渲染成 XLSX（默认，需 openpyxl）
│   └── build_report.py           # 同一 JSON 渲染成 DOCX（需 python-docx，按需使用）
└── references/
    ├── report-template.md        # 精简版报告规范 + JSON 数据格式
    ├── scoring-rubric.md         # 评分口径：通用维度 + 智能体岗位 9 维预设、分数锚点、稳定性判定、风险分级
    └── example.md                # 脱敏示例（虚构候选人）
```

## 使用

把 JD 和简历文件一起发给装好本 Skill 的 Agent，例如：

> 用 resume-screening 筛这批简历，岗位 JD 在附件里，薪资预算上限 30K，先给我定标清单确认。

Agent 会先回一份定标清单（硬门槛 + 维度 + 否决项），确认后逐份评估，最后按 `references/report-template.md` 的版式出报告。岗位维度可按 JD 调整；`scoring-rubric.md` 内置了 AI/智能体岗位的 9 维预设可直接套用。

## 说明

- 示例与模板中的候选人均为虚构，不含任何真实简历信息。
- 本 Skill 是筛选辅助工具，输出为建议与证据汇总，不自动淘汰任何候选人。
