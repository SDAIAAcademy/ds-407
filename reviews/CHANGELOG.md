# Changes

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
