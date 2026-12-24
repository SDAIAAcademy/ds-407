# Changes

## 2027.5.2 (2026-12-24)

No outcome, slide id, lab, data or question changed.

- Capstone notes: the deadline of the follow-up task is the one on the slide. The notes no longer ask you to confirm it.

## 2027.5.1 (2026-12-24)

No slide, lab, data, outcome or question changed.

- The audience line now opens with "Practitioners", the word the Academy uses for people who do, or are training to do, the hands-on work of a field. It said "Specialists". Who the course is for has not changed.

## 2027.5.0 (2026-12-22)

No outcome, slide id, checkpoint key, practice question, lab or figure changed.

- Day 2, session 1: the results of Lab 2.1 now come after the lab. `six-flaws`, `fix-one-at-a-time`, `agreement-table` and `disagreement-to-wording` follow it. `kappa` stays before it and explains the measure without the lab's result; the 0.25 is now on `agreement-table`. The notes follow the new order, and the note of `the-draft` no longer names a finding.
- All three days: other slides that gave the finished answer to a lab task now follow their lab, in the same order as before. The notes follow the new order.
  - Day 1: `rank-by-payback`, `not-every-step` (Lab 1.2); `hours-not-counts`, `rerun-cost` (1.3); `eight-scenarios` (1.4).
  - Day 2: `who-rushed`, `verification-rule` (2.2); `three-months`, `unaided-in-plan` (2.3); `the-rota`, `mentoring-pairs` (2.4).
  - Day 3: `scope-record` (3.1); `where-they-part`, `definition-card`, `assumption-breaks` (3.2); `three-options` (3.3); `q2-error`, `who-first` (3.4).
- What a lab needs is taught before it: the plan's 2-hour threshold (`the-draft`) and the severity anchor (`alone-then-compare`) for Lab 2.1, what makes a development plan (`skills-profile`) for Lab 2.3, and how juniors are paired with mentors (new slide `mentor-rule`) for Lab 2.4. `mentoring-pairs` keeps the result.
- Day 3: `the-reply` shows the four parts of a reply without the decision. `correction-notice` shows what a notice holds and the facts Lab 3.4 needs, without the cause of the error.
- The README and the notes of Day 1 say that five to ten minutes of a session are for the results after the lab. `queue-not-shortcut`, `unaided-practice` and `rank-by-payback` are reworded to fit their new neighbours.
- Capstone: the course promised each participant a private version of the analysis with a private key, and none exists. Everyone is now assessed on the supplied practice analysis, and the text says that its key is public. The marks go to the evidence, the ranking and the defence, not to the bare list of flaws. The second criterion of the rubric is now called "Review findings: evidence and ranking"; its 30 points, and all other points, are unchanged. Changed in the README, the capstone brief, the answer key and the slides (`own-variant`, `rubric`, `review` and notes).

## 2027.4.0 (2026-12-20)

The course promises only what it has, and one stored answer is corrected. No topic, outcome or answer key of a question changes.

- Removed: the supervised check of the capstone day, which had no analysis or key in the course, and its slide `supervised-check`. Its 20% of the marks goes to the other two parts: the capstone pack is now 60% (was 50%) and the chaired meeting 40% (was 30%). The points inside the rubric are unchanged. Passing is 70% overall and at least 60% on each of the two parts. The first review of Day 2 (Lab 2.1) stays without AI.
- Changed: the forty minutes of the check go to the brief and to questions on the pack and the meeting.
- Corrected: the stored answer of Lab 1.3, shown when the savings exercise is left undone, gave 18.4 hours saved a quarter and -0.6 in the first. It now gives 18.2 and -0.8, as the solved lab, the slide and the answer key do. Two rules change in `data/reference/reruns.json`: README drift saves 4.8 hours (was 4.9) and no seed 0.9 (was 1.0). `prepare_data.py` now rounds the hours first, as the lab does, and the answer key no longer explains a difference.
- Corrected: the same stored answer gave 1.1 hours lost for "no seed" (63 minutes). The solved lab prints 1.0, and the stored answer, the slide and the answer key now say 1.0 too.
- Changed: the notes of the capstone deck no longer mention briefs for the role players from a trainer's folder. The trainer briefs them from the slide on the meeting, its notes and the capstone README.

## 2027.3.1 (2026-12-20)

Corrections after a check of every figure against the labs. What the course teaches has not changed.

- Fixed: `verification-rule`, Lab 2.2 and the answer key now say that the hours under the rule (at most 14.7 a week) leave out the model-code drafts over the cap. Counted at two a week, those drafts take week 6 to 16.2 hours, and five are still unchecked after week 8.
- Fixed: `fix-one-at-a-time` takes the limit of 2 hours from the plan signed before the analysis; the draft sets no limit. `q-calib-02` says the same.
- Fixed: `uncertainty-number`, `check-pressure` and Lab 3.3 say that the signed plan sets the condition; the board did not sign it.
- Fixed: Labs 3.2 and 3.4 give 24 hours as the agreed value for a diverted call, not as its shortest possible wait.
- Fixed: the first checkpoint answer of Lab 1.1; four of the five under-checked requests with an error had more than a self-check, but less than their use called for.
- Fixed: the answer key gives the saving of Lab 1.3 as 18.2 hours a quarter (it said 18.4) and the reference rule set as 178 words (it said 176, as did the notes of `checkable-rule`).
- Fixed: the reason under one option of `q-rota-01` and the explanation of `q-verify-02`.
- Changed: `six-flaws` says why the weather closures are a minor finding in this draft; one wrong option of `q-press-04` is now clearly wrong; the explanation of `review-day1` is shorter.
- No answer key, outcome, slide id, lab data or lab calculation changed.

## 2027.3.0 (2026-12-20)

The teaching pace of the slides: ideas arrive one at a time, each term is introduced before it is used, and the course stands alone. What the course teaches has not changed.

- Added: `course-map` and `course-assumes` (a refresher of three ideas) on Day 1. Recap lines replace the slides that recalled other courses.
- Changed: most slides now show the question first and the answer, the figure or the conclusion in steps; the speaker notes say what each step shows. Headings that gave the answer are now neutral.
- Changed: 36 terms have a definition where they first appear; `course.json` lists them.
- Changed: `checkable-rule` now comes before `four-rule-kinds`; `eight-scenarios` shows four cases and leaves the other four to Lab 1.4; `vague-feedback` uses another finding than the checkpoint that follows it.
- Fixed: `hours-not-counts` no longer says that the most frequent failure costs the least; two rarer kinds cost slightly less.
- Fixed: `where-they-part` gives the ten calm months as 12.9 to 13.9 hours, as Lab 3.2 computes them (it said 13.0 to 13.9).
- Fixed: the second row of `demand-capacity` is now named "Checking still undone" instead of "Backlog"; `correction-notice` puts the duplicate check in the checklist at every level, since a published figure is never at level 1.
- Fixed: the notes of `rerun-cost` give the saving as Lab 1.3 prints it, 18.2 hours a quarter (they said 18.4).
- Changed: `risk-two-axes` is a plain table; `six-flaws` shows the names of the findings with their ratings.
- Changed: one sentence of text in Lab 3.2. No other figure, and no answer key, outcome, slide id or lab code, changed.

## 2027.2.0 (2026-12-14)

Source: the alignment review of the 2027 Data Science path, which gives each topic one owning course. The individual review checklist is taught in DS-310, verification of assisted work in DS-206, metric definitions in DS-307 and pre-committed analysis plans in DS-205 and DS-310; this course now teaches the head of unit's side of each.

- Prerequisites: DS-206 added beside DS-310; Day 1 recalls its repository and verification practice. DS-307 added, whose KPI definitions Day 3 session 2 recalls.
- Outcomes: LO1 adds repository rules and a payback rule for automating manual steps; LO3 plans the verification capacity the rules need, in place of auditing against them; LO5 agrees a KPI definition with the domain teams in place of an evidence threshold.
- Removed: Day 1 session 2, "A team review checklist" (`personal-to-team` to `check-every-level`), with Lab 1.2 and its data.
- Added: Day 1 session 2, "Automating error-prone manual steps" (`manual-step-errors` to `check-automate-first`), with a new Lab 1.2 and its data (an error log, eight manual steps, released and monthly cargo-dwell figures).
- Changed: Day 1 session 3, "Reproducibility as a team rule", is now a policy session: `rerun-rule` recalls DS-206 and DS-310, and `rerun-cost` shows what the policy saves; `dwell-repo`, `five-failures`, `the-silent-gap`, `failure-kinds` and `check-dangerous-failure` are replaced by `quarter-of-reruns` to `check-enforce-manual`, with a new Lab 1.3 built on a quarter's re-run record. The lab no longer re-runs a repository.
- Removed: Day 2 session 2, "Auditing assisted work" (`audit-not-review` to `check-audit-evidence`), with Lab 2.2 and its data.
- Added: Day 2 session 2, "Verification capacity for assisted work" (`assisted-volume` to `check-capacity`), with a new Lab 2.2 built on eight weeks of assisted drafts.
- Removed: Day 3 session 2, "Agreeing the evidence first" (`rule-before-result` to `check-threshold`), with Lab 3.2 and its data.
- Added: Day 3 session 2, "Agreed definitions and new methods" (`two-figures` to `check-new-method`), with a new Lab 3.2: one KPI under two definitions, and a queueing method tested on a known answer and reviewed early by an expert.
- Changed: Day 3 session 3 stands alone: the decision rule now comes from a supplied signed analysis plan (`data/signed_plan.md`), on `the-email`, `recompute-subgroup`, `three-options`, `decision-record` and `check-pressure`. Lab 3.3 starts from that file.
- Changed: the capstone's analysis agreement is now the scope and definition agreement (`hand-in`, `rubric` and the capstone README).
- Changed: the unit's reference standard adds clauses S-11 to S-14 (automation, verification capacity, KPI definitions, new methods).
- Questions: nine removed with their sessions; two re-pointed to the new slides of Day 1 session 3; sixteen practice questions added, one or two per session, with worked arithmetic in their explanations.
- Changed: the case organisation is described, not named: a fictional port authority with four terminals ("the port authority"), and its drafting assistant has no name. The labs' helper module is now `ports.py`, and quick mode is `PORTS_QUICK`.
- Review fixes: the case organisation is no longer placed on a real coast. `automation-bias` names DS-206's
  planned checking time. Three Day 2 table slides gain a one-line reading. `q-rerun-02` states that both runs
  were on one laptop. The README's outcome table, case study, capstone text and prerequisites follow `course.json`.
  Day 3 session 2 recalls owners, versions and agreeing a KPI from DS-307 (`definition-recall`, `owner-not-unit`,
  Lab 3.2) instead of teaching them again.
