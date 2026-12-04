# Report Spec — Slim XLSX Report

The report is a styled .xlsx workbook rendered by `scripts/build_report_xlsx.py` from a JSON data file (sheets: 总览 / 候选人卡 / 面试汇总）. Never deliver the report as Markdown text. Keep it slim: three parts only, no content repeated between parts. (`scripts/build_report.py` renders the same JSON to DOCX when a Word file is explicitly requested.)

## Part 1 — Overview (HR decision page)

Header table: role, hard gates (as confirmed in Step 1), date, batch, method.

One row per candidate:

| Rank | Candidate | Direction | Years | Marital status | Overall | Tier | Risk | Job stability (verdict · basis) | Recommended action |
|---|---|---|---|---|---|---|---|---|---|

- Marital status: resume-stated value, or "not mentioned". Record only; never scored.
- Overall and tier are filled in by the builder from the card scores (mean of numeric dimension scores; tiers per `scoring-rubric.md`). Do not hand-write a different number in the overview.
- Stability cell = verdict + one-phrase factual basis (tenure, job changes, gaps, coherent/incoherent moves). "To verify" is a valid verdict.
- Risk: High = integrity doubts (timeline contradictions, numbers without basis, unexplained gap > 12 months); Medium = salary over budget, gaps, weak match; Low = none of these.

Then 2–4 batch conclusion lines: first choice per direction and why; who must be checked before an interview slot is spent; any dimension weak across the whole batch.

## Part 2 — Candidate cards (one per candidate, decision-needs only)

Fixed order, nothing more:

1. Hard-gate checklist table: one row per gate — Pass / Fail / Not mentioned + one-phrase basis.
2. Risk flags (one line) and recommended action (one line).
3. Info fields table: education/school; expected salary; start date; marital status (resume-stated, record only); source channel; pipeline status. Absent = "not mentioned".
4. Timeline table: every education/employment segment with year–month start, end, duration. Then gap lines (between segments and the trailing gap to the screening date, in months) and timeline-check lines (each contradiction on its own line). Stability is judged from this table only.
5. Stability verdict with basis.
6. Conclusion: 2–3 sentences — strongest point, fit, main weakness.
7. Dimension scores as ONE line (e.g. "Business understanding 4 | Communication 3 | …"). Scores marked "to verify" are excluded from the overall.
8. Key evidence: at most 4 quoted excerpts — only the ones that decided the outcome (strongest strengths, decisive doubts). Full per-dimension evidence tables belong to an optional appendix for shortlisted candidates, produced only on request.
9. Doubts; phone-screen checklist; must-ask interview questions (2–3) — one line each, semicolon-separated.

## Part 3 — Interview summary

Table: candidate → must-ask questions. Plus batch notes (uniform probe for a batch-weak dimension; high-risk candidates are verified before interview slots are spent).

Closing note (printed by the builder): the report contains personal data for internal hiring use only; personal information such as marital status is recorded as stated and never scored; the report recommends, humans decide.

## JSON schema for the report builders

Top level:

- `role`, `hard_gates`, `date`, `batch`: strings for the header table.
- `overview`: array of `{rank, name, direction, years, marital, risk, stability, action}`. `overall` and `tier` may be omitted — the builder fills them from the matching card.
- `conclusions`: array of strings (batch conclusions).
- `cards`: array of card objects:
  - `name`, `direction`, `years`: strings.
  - `gates`: array of `[gate, result, basis]` rows.
  - `risk_flags`, `action`, `stability`, `conclusion`: strings.
  - `info`: array of `[field, value]` rows.
  - `timeline`: array of `[segment, start, end, duration]` rows (year–month strings).
  - `gaps`: array of strings, one per gap, with months.
  - `timeline_notes`: array of strings, one per contradiction.
  - `scores`: array of `[dimension, score]`; score is a number or "to verify".
  - `key_evidence`: array of `[dimension, quoted excerpt with source location]`, at most 4.
  - `doubts`, `phone_checklist`, `interview_questions`: arrays of strings.
  - `overall`, `tier`: optional overrides; normally omitted (builder computes).
- `interview_summary`: array of `[candidate, questions]`.
- `batch_notes`: array of strings.

See `references/example.md` for a worked miniature in this format.
