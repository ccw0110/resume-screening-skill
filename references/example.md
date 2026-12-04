# Worked Example (fictional candidates)

A miniature screening run showing the slim report shape. In real use this data is assembled as JSON and rendered to .docx by `scripts/build_report.py`. Both candidates are fictional.

Role: Backend Engineer (AI platform). Hard gates: bachelor's degree or above; ≥ 3 years; salary cap 30K/month; Hangzhou or remote. Screening date: 2026-08.

## Overview

| Rank | Candidate | Direction | Years | Marital status | Overall | Tier | Risk | Job stability (verdict · basis) | Recommended action |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Candidate A | AI platform | 6 | not mentioned | 4.2 | Worth interviewing | Medium | Stable — two employers in 6 years, no gaps | Interview; confirm salary first |
| 2 | Candidate B | AI platform | ⚠4/6 | not mentioned | 2.8 | General | High | To verify — last job ended 2024-05, nothing since | Phone-check timeline and the gap before any interview |

Batch conclusions: A is the first choice — clean trajectory, concrete evidence. B carries an unexplained trailing gap of about 27 months plus a years-of-experience contradiction; verify by phone before spending an interview slot.

## Candidate A — card (slim)

Gates: Direction Pass (AI platform services, ~4 years); Years Pass (6); Education Pass (bachelor's, stated); Salary Not mentioned; Start date Not mentioned.
Risk flags: [Medium] salary expectation unknown, may exceed budget.
Action: interview; phone-confirm salary and start date first.
Info: education bachelor's (stated); salary/start date not mentioned; marital status not mentioned (record only); channel/status omitted here.

Timeline:

| Segment | Start | End | Duration |
|---|---|---|---|
| Employer 1, backend engineer | 2020-07 | 2023-06 | 3 years |
| Employer 2, senior backend engineer | 2023-07 | present | 3 years+ |

Gaps: none. Timeline check: no contradictions; segments are back-to-back.
Stability: Stable — two employers in 6 years, no gaps, coherent direction.
Conclusion: complete platform-backend experience with concrete method and scale; weakest area is cross-team evidence.
Scores (one line): Business understanding 4 | Communication & collaboration 3 | Learning ability 4 | Professional depth 5 | Job stability 5 → overall 4.2 (builder-computed mean).
Key evidence: Professional depth 5 — 「Designed the rate-limiting layer for the inference gateway; p99 latency held under 200ms at 3,000 QPS」 (Employer 2, platform project).
Doubts: salary expectation not stated; the 3,000 QPS figure gives load scale but not the measurement method.
Phone-screen checklist: expected salary; start date; how the QPS figure was measured.
Must-ask: walk through the rate-limiting design and one production incident; which parts of the gateway were personally written.

## Candidate B — why "phone-check first" despite relevant keywords

Timeline table shows one segment ending 2024-05 and no segment after it: trailing gap ≈ 27 months to the screening date, unexplained in the resume → risk High, action phone-check first, per the gap thresholds. Timeline check also found: header states 4 years of experience, file name states 6; three projects all marked "present" with start dates 8 months apart; no per-job dates given. Stability verdict: to verify. Scores (only what the readable content supports): Business understanding 3 | Communication & collaboration 2 | Learning ability 3 | Professional depth 3 | Job stability "to verify" → overall 2.8.
