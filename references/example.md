# Worked Example (fictional candidates)

A miniature screening run showing the expected output shape. Both candidates are fictional.

Role: Backend Engineer (AI platform). Hard gates: bachelor's degree or above; ≥ 3 years; salary cap 30K/month; location: Hangzhou or remote.

## Overview

| Rank | Candidate | Direction | Years | Marital status | Overall | Tier | Risk | Job stability (verdict · basis) | Recommended action |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Candidate A | AI platform | 6 | not mentioned | 4.4 | Must interview | Medium | Stable — two employers in 6 years, no gaps | Interview; confirm salary first |
| 2 | Candidate B | AI platform | 4 | not mentioned | 3.1 | General | High | To verify — three "present" projects overlap; per-job dates missing | Hold; phone-check timeline before any interview |

Batch conclusions: A is the first choice; B's timeline cannot be reconciled from the resume and must be checked before spending an interview slot.

## Candidate A — review card (abridged)

HR quick view: Direction Pass (AI platform services, 4 years); Years Pass (6); Education Pass (bachelor's, stated); Location Pass (Hangzhou); Salary Not mentioned (gate: to confirm); Start date Not mentioned.

Trajectory & stability: 2020–2023 Employer 1, backend engineer; 2023–present Employer 2, senior backend engineer. Stable — two employers in 6 years, no gaps.

Timeline check: no contradictions found.

Dimension scores (excerpt):

| Dimension | Score | Evidence |
|---|---|---|
| Professional depth | 5 | 「Designed the rate-limiting layer for the inference gateway; p99 latency held under 200ms at 3,000 QPS」(Employer 2, platform project) |
| Job stability | 5 | Two tenures of 3 years each, no gaps (work history) |
| Communication & collaboration | 3 | No direct evidence — no cross-team or mentoring statements in the resume |

Doubts: salary expectation not stated; QPS figure gives load scale but not the measurement method.

Phone-screen checklist: expected salary; start date; how the 3,000 QPS figure was measured.

Must-ask: walk through the rate-limiting design and one production incident; which parts of the gateway were personally written.

## Candidate B — why "hold" despite relevant keywords

Timeline check found: resume header states 4 years of experience, file name states 6; three projects are all marked "present" with start dates 8 months apart; no per-job dates given. Stability verdict: to verify. Risk: High (integrity doubts). Action: phone-check the timeline first; score in detail only if it reconciles.
