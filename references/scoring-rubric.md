# Scoring Rubric

## Generic core dimensions (always include)

| Dimension | What it measures | Checkable signals in a resume |
|---|---|---|
| Business understanding | Depth of domain understanding; turning business pain points into solutions | Number of distinct domains delivered, domain knowledge (finance/law/operations…), requirement-translation detail |
| Communication & collaboration | Cross-team collaboration, requirement communication, mentoring | Cross-department work, leading projects, mentoring others |
| Learning ability | Speed and continuity of picking up new technology | Current tech stack, explicit frontier-following, career transitions, certifications |
| Professional depth | Depth in the role's core craft (role-specific signals from the JD) | Architecture/method detail, end-to-end ownership, hard problems solved |
| Job stability | Continuity of tenure and retention outlook | Single-tenure length, job-change frequency, gaps, industry/direction switches, project continuity |

Add 2–4 role-specific dimensions derived from the JD (Step 1 of the skill). Score every dimension 1–5.

## Preset: AI / Agent roles (9 dimensions)

Use this preset when screening AI engineer / agent roles; it extends the generic core.

| Dimension | What it measures | Checkable signals |
|---|---|---|
| Business understanding | As generic core | Cross-domain deliveries, domain knowledge, requirement translation |
| Communication & collaboration | As generic core | Cross-department collaboration, project leadership |
| Learning ability | As generic core | Latest stack, frontier-following statements, transitions, certifications |
| Agent understanding | Systematic grasp of agent architecture, orchestration, memory, tools | Multi-agent design, routing/orchestration, structured state, task-object design |
| Agent stability | Hallucination guards, failure recovery, human fallback, idempotency, rate limiting | Checkpoints, timeout/retry, human takeover, idempotency keys, degradation paths |
| Accuracy | Retrieval/generation quality and evaluation loops | Quantified metrics with basis, evaluation sets, trace IDs, bad-case attribution |
| Configuration agility | Speed of configuring/reusing capabilities | Low-code/config engines, rule engines, standardized tool protocols, prompt templates |
| Innovation | Original methods or non-standard solutions | Self-designed architecture, creative optimization paths, papers/open source/shipped work |
| Job stability | As generic core | Tenure, job changes, gaps, direction switches |

## Score anchors (what each number means)

- 5 — Resume shows end-to-end ownership with concrete method and scale: architecture or process detail, quantified results with definition and scale, personally attributable delivery.
- 4 — Solid, specific evidence of doing this work, minor gaps in depth or scale.
- 3 — The work is mentioned with some specifics, but shallow, partial, or mostly as a participant rather than an owner.
- 2 — Only skill-list mentions or vague claims; no project detail behind them.
- 1 — Absent, or the resume contradicts the claim.
- "To verify" — the resume does not contain enough readable material to judge (including parse-limited resumes). Not a number; excluded from the overall.

## Overall score and tiers

- Overall = the mean of the numeric dimension scores, rounded to 1 decimal. It is computed by the report builder script, never estimated by the model, so repeated runs agree.
- Tiers: Must interview ≥ 4.3 | Worth interviewing 4.0–4.2 | Backup 3.6–3.9 | General < 3.6 | Not recommended = hard-gate failure or core-direction mismatch (regardless of score).

## Scoring rules

- Every score needs a quoted excerpt with its source location. No evidence → "no direct evidence", scored low or "to verify".
- Numbers count only with definition + scale (test-set size, judging method). Bare result numbers are doubts, not credit.
- Self-evaluation sections ("personal strengths", adjectives) are the weakest evidence; weight concrete project detail over them.
- Never score from a resume: integrity/red-line behavior, spoken expression and logic, layered troubleshooting, process decomposition, true personal share of team results, the basis behind claimed numbers. These go to "to verify in interview".

## Job stability — judgment criteria

Judge only from the timeline table built in Step 2 of the skill (every segment with year–month start/end, every gap computed, including the trailing gap from the last segment's end to the screening date).

- Stable: single tenure ≥ 2 years; few job changes relative to total years; no gaps, or gaps with stated reasons; direction changes with a coherent thread.
- Unstable: average tenure < 1.5 years; frequent industry switches; gaps > 3 months unexplained; abnormally many overlapping "present" projects.
- To verify: the resume lacks per-job dates or trajectory detail. Say what is missing; do not guess.
- Always write the verdict with its basis in one phrase, e.g. "Stable — 3 years at one employer, no gaps" or "To verify — per-job tenure not stated".

Gap thresholds (internal and trailing gaps count the same):

- Gap > 3 months: must be listed in the timeline check and named in the stability basis.
- Gap > 6 months, unexplained in the resume: stability verdict capped at "to verify"; risk at least Medium.
- Gap > 12 months, unexplained in the resume: risk High; recommended action is phone-check first, regardless of dimension scores. Example: last job ended in 2024 and nothing since — that is a gap of well over a year and must be flagged, not passed over.

## Risk levels

- High: integrity doubts — timeline contradictions, numbers without any stated basis, overlapping "present" projects that cannot all be full-time.
- Medium: expected salary likely over budget, employment gaps, partial direction match, thin resume (e.g., image-only) that limits verification.
- Low: none of the above.
