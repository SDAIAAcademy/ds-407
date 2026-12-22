# Answer key for trainers: DS-407 on the port authority case

All data is synthetic, written by `prepare_data.py` (seed 407; each data section has its own random stream, so a
change in one section leaves the others as they are). The numbers below are those of the solution runs.

## Day 1

**Lab 1.1 · Six requests, four levels** (`data/requests.json`, `data/second_reviewer_grades.json`)
- Planted: 10 of 30 logged requests are under-assured by the reference matrix (R03, R04, R05, R07, R13, R18, R21, R24,
  R29, R30); 5 of them had an error after release, against 1 of the other 20. R07 and R19 have the same profile and
  got level 1 and level 3.
- Reference levels of the new requests: N1 2, N2 3, N3 4, N4 3, N5 1 (plus the data protection officer's check),
  N6 3. The solution reaches 6 of 6 with the second reviewer; the check passes at 5.
- Common trap: N4 graded level 2 (the public escalator forgotten); N5 graded 2 for personal data.

**Lab 1.2 · Which manual step to automate first** (`data/manual_steps.json`, `data/error_log.csv`,
`data/dwell_monthly.csv`, `data/dwell_released.csv`)
- 24 errors last year; 18 from manual steps: M2 5, M7 4, M1 3, M4 2, M8 2, M3 1, M6 1, M5 0.
- Payback at 300 SAR an hour: M1 1.1 months (19,200 SAR a year against 1,800 to automate), M3 1.4, M7 1.6, M4 1.9,
  M2 3.3, M5 5.5, M8 14.7, M6 16.0. M2 takes the most time (about 22 hours a year) but its errors are cheap.
- Parallel run of the automated M1 filter: 10 of 12 months agree; months 4 (released 4.97, automated 4.42) and 9
  (4.63 against 4.48) differ, and both are M1 errors found after release. The M1 error of month 6 was caught in
  review, so its released figure agrees. A filter on "not export" (keeps transshipment) agrees with 0 of 12 months.
- Common trap: ranking by time alone (M2 first), or payback from the error cost alone.

**Lab 1.3 · Rules from a quarter of re-runs** (`data/rerun_record.csv`, `data/enforcement.json`, `data/repos/cargo_dwell/`)
- 40 re-runs, 23 with at least one failure, 38 failures, 26.0 hours lost. Hours by kind: manual step 9.8 (4 failures),
  README drift 5.1 (6), missing input 5.0 (5), no lock file 2.5 (7), absolute path 1.3 (9), undefined column 1.2 (4),
  no seed 1.0 (3). The first 80% of hours: manual step, README drift, missing input, no lock file.
- `U.repo_lint` on `cargo_dwell` finds five kinds: absolute path (line 4), missing input (`data/berth_lookup.csv`),
  no seed (an unseeded sample), no lock file, README drift (`containers.csv`).
- Reference enforcement: automated checks for absolute path, lock file, README drift, missing input and seed; a
  template for undefined columns (a reviewer item would cost 3.3 hours a quarter for 1.2 lost); a reviewer item for
  the manual step (a script cannot see it). Saved 18.2 hours a quarter after 19 hours of setup (first quarter -0.8).

**Lab 1.4 · Rules for assisted work** (`data/guidelines_digest.json`, `data/scenarios.json`)
- Reference decisions: S1 allowed; S2 breach C1 (restricted roster); S3 breach D1 (no disclosure); S4 needs action
  K1, K2; S5 breach V1 (unchecked 18%); S6 allowed; S7 needs action U1 (the stretch rule); S8 breach C2 (unapproved
  tool). The reference rule set has 178 words.

## Day 2

**Lab 2.1 · Two reviewers, one analysis** (`data/repos/berth_delay/`)
- Seeded flaws and reference severities: C1 no baseline (3); C2 diverted calls dropped, 17 before and 35 after at T2,
  33 of them feeders (2); M1 "halved" against a printed 42% reduction (2); M2 weather closures in T2's before period
  (1, because fixed alone it leaves the headline at -5.36 h); m1 minutes label on hours (1); P1 vessel masters' codes and mobile numbers in table 5 (3, by the standard).
- The second reviewer's ratings: C1 3, C2 3, M1 2, M2 2, m1 1, P1 1. Agreement 50%, weighted kappa 0.25; the gap of two is P1.
- Headline by fixes: none -5.36 h (extend); C1 -1.37; C1 and C2 -0.94; C1, C2 and M2 -0.78 (do not extend as it is).

**Lab 2.2 · Verification hours for assisted drafts** (`data/assisted_drafts.csv`, `data/verification.json`)
- 285 drafts in eight weeks: 22 to 26 a week, then 44 to 50 from week 5. Full-check demand by week: 10.0, 12.3, 9.7,
  11.2, 19.7, 18.4, 22.1, 16.2 hours against 16 budgeted; backlog 3.7, 6.1, 12.2, 12.4 hours in weeks 5 to 8.
- Short checks (under 40% of the minutes needed, no finding): 39, in weeks 6 (12), 7 (10) and 8 (17); A11 12 and
  A07 7 (every check either made in weeks 6 to 8); 15 of the 39 at level 2 or 3. Full checks find something in 23%
  of drafts, short checks in none.
- Reference rule: all of level 2 and above in full, one in four at level 1 with a 2-minute check of the rest, at
  most two model-code drafts a week: 11.3, 14.7, 13.4, 11.7 hours in weeks 5 to 8. Without the cap week 7 needs 17.9.
  These hours leave out the model-code drafts over the cap. Counted at two a week, they take week 6 to 16.2 hours,
  and 3, 2, 5 and 5 drafts wait at the end of weeks 5 to 8.
- Common trap: sampling level 2 drafts to fit the hours; the check cannot catch it, so ask which drafts reach a decision.

**Lab 2.3 · Feedback and a three-month plan** (`data/new_analyst_review.json`, `data/analysts.json`)
- Raise F2, F1, F7 (a missing comparison group, the wrong population in an average, unverified assisted cells).
  Her profile: methods, inference and assisted-work verification at 1 of 4. The plan keeps unaided work in month 3.

**Lab 2.4 · A quarter's review rota** (`data/pipeline_q1.json`)
- 40 analyses: 10 at level 1, 14 at level 2, 12 at level 3, 4 at level 4. Senior hours needed 184, available 150:
  short by 34. Five co-signed level 3 reviews (8 hours saved each) close it. The reference rota is in
  `data/reference/rota.json`; A01 and A02 end at 100% of their review hours.

## Day 3

**Lab 3.1 · A result in a week** (`data/inventory.json`, `data/roles.json`)
- Days with review: Q-a 2.5, Q-b 1.5, Q-c 1.5, Q-d 8, Q-e 5. The constraint changes on the fourth message: four
  working days and the feeder question. Option B (Q-a and Q-b, 4.0 days) answers both.

**Lab 3.2 · One definition, one new method** (`data/kpi_definitions.json`, `data/new_method.json`)
- Berth waiting per call, months 1 to 12: marine operations (every call, diverted at 24 hours, weather closures in)
  14.09 hours; commercial affairs (recorded waits only, weather closures out) 13.26. By month the gap is 0.10 to
  0.41 hours except in the storm months: 3.26 in month 3 and 3.82 in month 4.
- The reference card: owner the director of marine operations, signed by both domain teams and the head of unit,
  weather closures in with their share on a second line, diverted calls at 24 hours and counted separately, version 1.0.
- M/M/c (Erlang C) with 0.15 arrivals an hour and 20 hours at the berth: 10.19 hours with 4 berths, 2.36 with 5.
  Five simulated runs of 100,000 vessels: 9.89, 10.62, 10.48, 9.80, 9.84 (mean 10.13, interval 9.78 to 10.48): the
  formula passes. Booked arrivals with steadier berth times: 2.59 hours with 4 berths, 0.44 with 5, so the fifth berth
  saves about 2.2 hours, not 7.8.

**Lab 3.3 · Drop the feeder result?** (`data/commercial_request.md`, `data/signed_plan.md`, `data/unit_standard.md`)
- The slot-booking estimate: -0.78 h a call overall; feeders +6.32 h, other types -2.88 h. Both conditions of the
  signed plan's decision rule fail (a fall of at least 2.0 hours; no vessel type more than 2.0 hours worse).
- 278 feeder calls at T2 after the change, 33 diverted. Decision: keep the table with context (S-7, S-8; Fairness,
  Transparency & Explainability, Accountability & Responsibility).

**Lab 3.4 · A quality statement and a correction** (`data/containers_q2_released.csv`)
- Weeks 5 and 6 loaded twice: 1,080 duplicated rows. Released Q2 mean import dwell 4.07 days; corrected 4.32.
- Stretch, who is told: the board secretary (the paper of record), then the ministry indicator team, then the readers
  of the quarterly note. The slide `who-first` of Day 3 gives the same order.

## Capstone (`capstone/data/`, the practice analysis)
- `staffing.py` divides the mean of 10.7 night jobs by 3 jobs a pilot and recommends 4 pilots in place of 6.
- Planted: the mean in place of the busy nights (95th percentile 18 jobs); the tanker season (nights 150 to 210,
  mean 15.4 jobs) averaged away; "3 jobs a pilot" with no regard to job hours (mean 2.7 hours a job); a safety use
  that needs level 4; no decision rule and no uncertainty.
- Everyone is assessed on this analysis, and this key is public. Mark the evidence behind each finding, the ranking by
  effect on the decision and the defence in the meeting. A bare list of these flaws earns no marks.
