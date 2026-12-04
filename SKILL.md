---
name: resume-screening
description: "Screen and evaluate batches of resumes against a job description for HR. Use when the user provides a JD plus one or more resumes (PDF, DOCX, TXT, or image resumes) and wants structured screening with hard-gate checks, evidence-based dimension scoring, job-stability assessment, risk flags, a ranked overview, per-candidate review cards, phone-screen checklists, and interview questions. Every judgment must quote the resume text as evidence. Anything not stated in a resume is marked as not mentioned and never inferred."
---

# Resume Screening

Screen a batch of resumes against one job description and produce an HR-ready evaluation report. The hiring decision always stays with the human; this skill produces recommendations with evidence, never automatic rejections.

## Inputs

- A job description or role brief. If the user only names a role, ask for the JD or the hard requirements before screening.
- One or more resumes: PDF, DOCX, TXT, or image files (read image resumes via OCR).
- Optional: salary budget, headcount, interview capacity. If a salary budget is not given, mark salary checks as "to confirm" instead of guessing.

## Workflow

### Step 1 — Set the standard from the JD (confirm before screening)

Extract from the JD and present to the user for confirmation:

- Hard gates: education minimum, years-of-experience minimum, work location, salary budget cap, start-date requirement, must-have skills/certifications.
- Scoring dimensions: derive 6–9 dimensions from the JD. Always include the generic core (business understanding, communication & collaboration, learning ability, professional depth, job stability) plus role-specific dimensions from the JD. A worked preset for AI/Agent roles is in `references/scoring-rubric.md`.
- Veto items: conditions that end consideration regardless of score (e.g., core direction completely mismatched, timeline that cannot be reconciled).

Do not start scoring until the user confirms the gates and dimensions. If the user says "just run it", use the JD as-is and state the gates you assumed at the top of the report.

### Step 2 — Parse each resume into a fixed info card

For every resume, extract exactly these fields; write "not mentioned" for anything absent:

- Name, target direction, total years of experience
- Education / school
- Current city / expected city
- Expected salary, earliest start date
- Marital status — record only what the resume itself states; see Hard Rules
- Career trajectory: one row per job (start–end, employer, title); flag employment gaps explicitly
- Source channel, if known

Read the full resume, including project sections. Do not skim only the summary.

Then build the timeline mechanically, in writing, before any judgment:

- List every segment (education and employment) with start and end in year–month form. If a date is given as a year only, note the assumption you used.
- Compute every gap between consecutive segments, in months.
- Compute the trailing gap: from the end of the most recent segment to the screening date. If the latest segment has already ended (no "present" role), a trailing gap exists even though no later segment bounds it — this is the most commonly missed gap; always compute it explicitly. A candidate whose last job ended two years ago has a roughly two-year gap, and it must appear in the report.
- Sum the segment durations and compare against the claimed total years of experience.

Write this timeline table into the candidate's card. Assess stability and timelines only from this table, never from a general impression of the resume.

### Step 3 — Hard gates and vetoes first

Before scoring, deduplicate: the same person may appear more than once (multiple files, multiple channels, an updated version). Match on name plus school/employer/phone fragment; merge duplicates into one card and note the sources.

If a resume cannot be fully read (image resume with failed OCR, corrupted file), mark it "parse-limited": extract what is readable, mark everything else "to verify", and never score dimensions from unreadable content.

Check hard gates before scoring. A candidate who fails a hard gate is not scored in detail; record which gate failed and stop there. Check veto items (especially timeline consistency: stated total years vs. job history vs. file name vs. overlapping "present" projects). Every contradiction found goes into the timeline check, verbatim.

### Step 4 — Score dimensions with evidence

Score each dimension on a 5-point scale using the anchors in `references/scoring-rubric.md`. Every score must be backed by a quoted excerpt from the resume (「」quotes) with its source location (section or project name). A dimension with no evidence in the resume is marked "no direct evidence" and scored low or "to verify" — never scored from impression or from the candidate's self-evaluation alone.

Do not compute the overall score yourself. The report builder computes it as the mean of the numeric dimension scores (see Step 6), so the number is identical across runs.

Numbers count only when both the metric's definition and its scale are given (e.g., accuracy with test-set size and method). A bare result number (100% accuracy, 95% interception) is flagged as a doubt, not credited.

### Step 5 — Job stability and timeline check

Assess job stability only from checkable facts, and always state the basis in one phrase:

- Stable signals: single tenure ≥ 2 years, few job changes, no gaps (or explained gaps), career moves with a coherent thread.
- Unstable signals: average tenure < 1.5 years, frequent industry switches, gaps > 3 months unexplained, abnormally many overlapping "present" projects.
- If the resume does not contain enough trajectory detail, the verdict is "to verify" — never force a judgment. "To verify" items go to the phone-screen checklist (ask about reasons for leaving each job).

Gap thresholds (from the Step 2 timeline table; internal and trailing gaps count the same):

- Any gap over 3 months must be listed in the timeline check and named in the stability basis.
- A gap over 6 months with no explanation in the resume caps the stability verdict at "to verify" and sets risk to at least Medium.
- A gap over 12 months with no explanation in the resume sets risk to High and the recommended action to phone-check first, regardless of dimension scores.

Run the timeline check separately: total-years consistency, overlapping projects, gaps. List every contradiction as its own line.

### Step 6 — Produce the report as an XLSX file

The deliverable is a styled .xlsx workbook, never Markdown text in the chat. Assemble the report data as JSON following the schema in `references/report-template.md`, then render it:

    python3 scripts/build_report_xlsx.py report-data.json 简历评估报告.xlsx

(Requires Python 3 with openpyxl; if unavailable, install it or tell the user instead of falling back to Markdown. A DOCX renderer, `scripts/build_report.py` with python-docx, is included for users who explicitly ask for a Word file; the workbook is the default.)

Keep the report slim — HR reads it to make decisions, not to study. Exactly three parts:

1. Overview (one page): one row per candidate — rank, name, direction, years, marital status (as stated / "not mentioned"), overall score, tier, risk level, job stability (verdict + one-phrase basis), recommended action. Plus 2–4 batch conclusion lines.
2. One card per candidate, only what a decision needs: hard-gate checklist, risk flags, recommended action, info fields, the timeline table with gaps, stability verdict, one-line conclusion, dimension scores as a single line, key evidence (at most 4 items — only the decisive quotes), doubts, phone-screen checklist, must-ask interview questions.
3. Interview summary table, plus a uniform probe if a dimension was weak across the batch.

Do not repeat the same content in multiple parts: the overview carries conclusions only, the card carries the supporting facts. Full per-dimension evidence tables are not part of the standard report; produce them only as a separate appendix, and only for shortlisted candidates, when the user asks.

Tiers: Must interview ≥ 4.3 | Worth interviewing 4.0–4.2 | Backup 3.6–3.9 | General < 3.6 | Not recommended = hard-gate failure or core-direction mismatch. Adjust the bands per role if the user asks, but keep one band set for the whole batch.

Risk levels: High = integrity doubts (timeline contradictions, numbers without basis); Medium = salary over budget, gaps, weak match; Low = no obvious risk.

## Hard rules

- Evidence only. Every judgment quotes the resume. What is not in the resume is "not mentioned"; never infer, complete, or assume.
- Personal information such as marital status and age is recorded only as the resume states it. It is never scored, never affects stability judgments, tiers, or recommendations.
- Items a resume cannot judge — integrity/red-line behavior, spoken expression and logic, layered troubleshooting, process decomposition, true personal share of team results, the basis behind claimed numbers — are never scored at screening. List them as "to verify in interview".
- The report recommends; the human decides. Never present a screening result as an automatic rejection.
- When writing examples or samples, use fictional candidates only. Never put real candidates' names or details into reusable templates.
