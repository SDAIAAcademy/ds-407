---
course: "Leading Analytical Work: Review, Standards and Stakeholders"
code: "DS-407"
version: "2027.5.2"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-407/"
---

# Leading Analytical Work: Review, Standards and Stakeholders

Set the unit's quality standard, run review as a system, and hold the line on evidence with sponsors

Participants lead the analytics unit of a fictional port authority with four terminals (the case organisation): twelve analysts whose work increasingly starts as an assistant's draft. They write a proportionate quality-assurance standard, decide which manual steps to automate, turn a quarter of re-runs into repository rules, set the unit's rules for AI-assisted work and the hours to verify it, review colleagues' analyses and turn findings into feedback, agree a KPI definition with the domain teams that own it, and negotiate scope and deadline with role-played sponsors, one of whom asks for an unfavourable result to be dropped. DS-310 teaches reviewing one analysis; this course sets the standards and runs the system.

- **Audience:** Practitioners. Data scientists who have completed the level 300 core and practicum, or can show equivalent work: an analysis they led from question to recommendation and defended.
- **Prerequisites:** DS-310 Problem Framing and Analytical Review; DS-206 Analysis with AI Assistants: Delegate, Verify, Reproduce; DS-307 Metrics, Semantic Models and Dashboards; Has reviewed an analysis written by someone else and written comments the author acted on; Uses version control for analysis code; Setup: a laptop processor with uv, or Google Colab. Nothing downloads a model; a free hosted model key is optional (every assistant and tutor cell has a stand-in). Run 00_setup_check before Day 1; see labs/README.md.
- **Case study:** A fictional port authority: The port authority is the case organisation; its analytics unit of twelve analysts serves marine operations, commercial affairs, finance and staffing, with more and more work starting as a draft by the unit's drafting assistant. Participants, as the unit's head, write the assurance standard from a log of 30 requests, choose which manual step to automate from a year of errors, write repository rules from a quarter of re-runs, set rules for assisted work and the hours to verify it, calibrate severity with a second reviewer on a seeded-flaw berth-delay analysis, write feedback and a review rota, agree a KPI definition and test a queueing method new to the unit, and negotiate scope and a pressured subgroup finding with two role-played sponsors. The capstone is the quality-assurance pack for the marine pilot staffing analysis. All data is synthetic and generated with a fixed seed.

## Outcomes

- LO1 (Performance): Design a proportionate quality-assurance standard for analytical work, with assurance levels, sign-off rules, repository rules and a payback rule for automating manual steps, given the unit's log of 30 requests with their uses and risks, its error log and its record of re-runs
- LO2 (Performance): Review analyses by others, including assistant-drafted ones, rank findings by their effect on the decision and calibrate severity with a second reviewer, given three seeded-flaw analysis repositories
- LO3 (Performance): Design rules for AI-assisted analysis covering verification, disclosure and the process evidence each analyst keeps, and plan the verification capacity they need, given the national generative AI guidelines and the unit's log of assisted drafts
- LO4 (Applied): Prepare feedback and a development plan for an analyst from review findings, given a reviewed notebook and the analyst's skills profile
- LO5 (Performance): Lead a negotiation with a sponsor on scope and deadline, and agree a KPI definition with the domain teams that own it, recording both, given a role-played sponsor whose constraints change during the meeting and two teams' definitions of one KPI
- LO6 (Performance): Decide how to respond to pressure to change or suppress a finding, and record the reasons, given a scripted request to remove an unfavourable subgroup result

## Day 1: Set the standard

An assurance standard, manual steps automated, re-runs as a policy and rules for assisted work

#### [day1#title] Set the standard

*SDAIA Academy · Leading Analytical Work: Review, Standards and Stakeholders*

Day 1: An assurance standard, manual steps automated, re-runs as a policy and rules for assisted work

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-407

#### [day1#agenda] Set the standard

*Today*

- **Session 1 · Assurance proportionate to risk**: Four roles, business risk as effect and likelihood, and four assurance levels a peer can apply
- **Session 2 · Automating error-prone manual steps**: Find the manual steps where errors enter, rank them by yearly cost against the cost to automate, and switch only after a parallel run
- **Session 3 · Reproducibility as a team rule**: From a quarter of re-run failures to a repository policy: a rule for each costly kind, its evidence and how it is enforced
- **Session 4 · Rules for AI-assisted analysis**: What an analyst verifies, discloses and keeps when an assistant drafts the work

#### [day1#course-map] The course at a glance

*Leading Analytical Work: Review, Standards and Stakeholders*

#### [day1#course-assumes] Three ideas this course takes as known

*Refresher*

- A repository holds an analysis: its code, its inputs, a README that explains them, and every saved version.
- To re-run an analysis is to run it again from its repository and compare the figures with the report.
- A generative AI assistant drafts code, numbers and text that can read well and still be wrong.

#### [day1#the-unit] An analytics unit of twelve, and you lead it

*The case*

- **A fictional port authority**: four terminals, marine pilots and tugs, a board that decides tariffs and capital
- Marine operations, commercial affairs, finance and staffing send the unit requests
- Three senior analysts, six mid-level, three juniors
- More and more drafts start with the unit's **drafting assistant**

- **Your job.** No longer to review one analysis well: to have every analysis reviewed well enough, by someone, on time. Today the unit has no shared rule for that.

### Session 1: Assurance proportionate to risk

#### [day1#s1] Assurance proportionate to risk

*Session 1*

- Explain the four assurance roles and why the assurer is independent of the analyst
- Grade a request by the effect of an error and the complexity of the work
- Assign an assurance level with a matrix a peer applies the same way

Course map: Day 1 of 3, session 1 of 4

#### [day1#log-shows] 30 requests: how often did a reader find an error after release?

*Last year's log*

Assurance is the checking an analysis gets before anyone uses it. Ten of the 30 got less than their use called for: a board paper on a fee, a public figure on cargo dwell (the days a container stays in port).

- **5 of 10** under-assured requests had an error found after release
- **1 of 20** of the others did

- **Two crane requests.** Alike in every way. One got a self-check, the other an independent review.

#### [day1#four-roles] Who asks, who does, who checks, who signs?

*Four roles*

- **Commissioner.** Asks for the analysis and owns the decision it serves; also called the sponsor
- **Analyst.** Does the work and checks it first
- **Assurer.** Checks it independently, to the level required
- **Approver.** Signs off that it is fit for its use

> **The assurer is never the analyst.** The AQuA Book, the UK government's guide to quality analysis (2025), names these roles; the more important the output, the greater the separation.

#### [day1#risk-two-axes] How much checking does a request deserve?

*The matrix*

Four levels: 1 is a self-check, 4 is two independent reviewers.

| Effect \ complexity | low | medium | high |
| --- | --- | --- | --- |
| high | 3 | 3 | 4 |
| medium | 2 | 2 | 3 |
| low | 1 | 1 | 2 |

Proportionate assurance: more checking where an error does more harm (effect) or is more likely (complexity).

#### [day1#four-levels] Each level names who checks, who re-runs and who signs

*The levels*

| Level | Assurer | Re-run | Approver |
| --- | --- | --- | --- |
| **1** Self-check | The analyst, with the checklist | By the analyst | The requester's manager |
| **2** Peer review | Another analyst of the unit | By the reviewer | A senior analyst |
| **3** Independent review | A senior analyst who took no part | By the reviewer, from the repository | The head of the unit |
| **4** Second opinion | A senior analyst and a second reviewer | By both | Head of unit and requesting director |

#### [day1#escalators] Some uses add a level: the escalators

*Beyond the matrix*

- **Public release.** The figure leaves the authority: a bulletin, a ministry indicator. A published error cannot be quietly corrected.
- **Safety use.** The result sets pilots on duty, a navigation limit or a safety rule. An error falls on people, not on a budget.

> **Personal data** does not raise the level. It adds a check by the data protection officer before the output leaves the unit.

#### [day1#definitions-matter] Will a colleague reach the same level with your definition?

*Testing the standard*

One definition: "Medium effect: a moderate impact."

1. **1 · You grade** effect, complexity, public, safety for six new requests
2. **2 · A peer grades** the same six, alone, with your definitions
3. **3 · Compare levels** every difference points at a definition

> **A peer applies your words, not your intentions.** Write what an error would change: "an operational decision for a month or more".

#### [day1#six-requests] Six requests the unit received this month

*For the lab*

| Id | Request | Use |
| --- | --- | --- |
| N1 | Weekly berth occupancy for the terminal planning meeting | Planning decision |
| N2 | Revenue estimate of a proposed tariff change | Board paper |
| N3 | Arrival-delay model to allocate marine pilots at night | Safety staffing |
| N4 | Average cargo dwell for the annual public statistics | Public statistic |
| N5 | Staff survey summary for human resources | Internal note, personal data |
| N6 | Evaluation of the berth-allocation pilot: continue or stop | Board decision |

#### [day1#check-public-statistic] A simple count for a public statistic: which level?

*Checkpoint*

**Question:** N4: mean import dwell by quarter, one source, a method the unit runs every month. It goes into the authority's published annual statistics. With the matrix and escalators on the earlier slides, what level?

- A. Level 1: the method is simple
- B. Level 2: medium effect, low complexity
- C. Level 3: level 2 from the matrix, plus one for public release
- D. Level 4: anything public gets the highest level

#### [day1#lab-1-1] Six requests, four levels

Lab 1.1 · 25 min

Read the unit's log of 30 requests, write the assurance matrix with its escalators, grade six new requests by risk and complexity, and compare your levels with a second reviewer's.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_1_assurance_levels.ipynb)

- [ ] Read the log: where errors after release came from (5 min)
- [ ] Write the matrix and its escalators (7 min)
- [ ] Grade the six new requests (7 min)
- [ ] Compare with the second reviewer and tighten one definition (6 min)
- [ ] ✱ Stretch: Add the sign-off rules: who may approve at each level

### Session 2: Automating error-prone manual steps

#### [day1#s2] Automating error-prone manual steps

*Session 2*

- Trace the errors in recurring outputs to the manual steps that let them in
- Rank manual steps by the yearly cost of their time and errors against the cost to automate
- Prove an automated step with a parallel run on months whose figures are known

Course map: Day 1 of 3, session 2 of 4

#### [day1#manual-step-errors] 24 errors: how many came from a step done by hand?

*Last year's error log*

**18 of 24** came from the eight manual steps between a source and a recurring figure

| Item | Value |
| --- | --- |
| M2 copy sheets | 5 |
| M7 filter dates | 4 |
| M1 drop transshipment | 3 |
| M4, M8 | 2 each |
| M3, M6 | 1 each |

Transshipment: containers that change ship here and never enter the country.

#### [day1#two-costs] A manual step costs time every run, and errors now and then

*What a manual step costs*

- **Time.** Runs a year × minutes a run, at 300 Saudi riyals (SAR) an hour
- **Errors.** Errors last year × the cost of one: rework, a correction, a wrong decision
- **Payback.** The months until the saving covers the cost: cost to automate ÷ yearly cost × 12

#### [day1#one-filter] Step M1, by hand and then in code

*Automating M1*

- Every month an analyst deleted the transshipment rows in a spreadsheet
- Three times last year some rows were left in
- In code, the definition is one line a reviewer can read, the same every month

```python
# file: monthly dwell
imports = boxes[boxes.move_type == "import"]
dwell = (imports.groupby("month")
         .dwell_days.mean().round(2))
```

#### [day1#parallel-run] Twelve months were released by hand. In how many will the code agree?

*Before switching*

| Month | Released by hand | Automated | Explained by |
| --- | --- | --- | --- |
| 1 to 3, 5 to 8, 10 to 12 | equal to the second decimal |  |  |
| 4 | 4.97 days | 4.42 days | an M1 error found after release |
| 9 | 4.63 days | 4.48 days | an M1 error found after release |

> **A parallel run.** The new step runs beside the old one on every month whose figure is known; each difference is explained before the old step stops.

#### [day1#wrong-automation] This filter runs without an error. Is it right?

*Another filter*

```python
# file: monthly dwell
imports = boxes[boxes.move_type != "export"]
```

- It keeps transshipment: 0 of 12 months agree
- Its figures look right; only the comparison with known months shows the fault
- Automation moves the risk into code: the parallel run tests the code

#### [day1#switch-over] What do you write down before the manual step stops?

*The decision record*

- The step, its errors and its payback
- What the parallel run compared, and how many months agreed
- How long both run together, and when the manual step stops

- **A decision with an owner.** A senior analyst owns the code. The head of unit signs the switch after two more months of agreement.

#### [day1#check-automate-first] Which step first?

*Checkpoint*

**Question:** A weekly copy step takes 22 hours a year and caused five cheap errors. A monthly filter takes four hours a year, but its three errors cost 18,000 SAR. Automating the filter costs 1,800 SAR. Which do you automate first?

- A. The weekly copy step, because it takes the most time
- B. The monthly filter, because it pays back in about one month
- C. The weekly copy step, because it caused the most errors
- D. Neither, until every step can be automated together

#### [day1#lab-1-2] Which manual step to automate first

Lab 1.2 · 25 min

From last year's error log, count the errors of each manual step, rank the eight steps by payback, automate the monthly cargo-dwell filter and run it beside twelve released months, and write the decision record.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_2_automate_manual_steps.ipynb)

- [ ] Count the errors by step (5 min)
- [ ] Yearly cost and payback, then rank (7 min)
- [ ] Automate one step and run it in parallel (8 min)
- [ ] Write the automation decision (5 min)
- [ ] ✱ Stretch: Choose the second step, and say why not the one that takes the most time

#### [day1#rank-by-payback] Which step did you put first?

*The ranking*

| Step | Time (SAR) | Errors (SAR) | To automate (SAR) | Payback (months) |
| --- | --- | --- | --- | --- |
| M1 drop transshipment by hand | 1,200 | 18,000 | 1,800 | 1.1 |
| M2 copy four terminal sheets | 6,500 | 4,500 | 3,000 | 3.3 |
| M3 retype tariff totals | 600 | 12,000 | 1,500 | 1.4 |
| M7 filter dates by hand | 600 | 6,000 | 900 | 1.6 |
| M8 match files by vessel name | 1,800 | 8,000 | 12,000 | 14.7 |

**M2 takes the most time; M1 pays back first.**

#### [day1#not-every-step] What do you do with a step that pays back slowly?

*The slow ones*

- **M8 · match files by vessel name.** 40 hours to automate, because names are spelled differently in the two files. Payback 14.7 months.
- **M6 · annual chart labels.** Once a year, two hours. Payback 16 months.

> **The limit is one year.** Both steps stay manual.

> **With a written check.** A second person compares the matched count, or the labels, before release.

### Session 3: Reproducibility as a team rule

#### [day1#s3] Reproducibility as a team rule

*Session 3*

- Rank re-run failures by the hours they cost, not by how often they occur
- Write repository rules a reviewer can check, each with its evidence
- Choose how each rule is enforced, by template, automated check or reviewer item, from its cost and what it can see

Course map: Day 1 of 3, session 3 of 4

#### [day1#rerun-rule] Every analyst has habits; the unit needs one policy

*From habits to a policy*

> **Recap.** A lock file pins package versions; a seed makes random steps repeat; an absolute path works only on its author's laptop.

- **At unit scale.** The unit's standard: from level 2 the reviewer re-runs every analysis. The log of those re-runs shows which habits fail; the policy follows.

#### [day1#quarter-of-reruns] 40 analyses were re-run: how many failed at least once?

*Last quarter*

**23** of 40, with 38 failures in all

- Reviewers log every failure: its kind, and the minutes it cost
- Together 26 hours: three days of a senior reviewer, every quarter
- Seven kinds. One is README drift: the README names files or numbers the repository no longer holds

#### [day1#rule-shape] Turn each wish into a rule two reviewers read the same way

*One rule*

| A wish | A rule | Evidence |
| --- | --- | --- |
| Keep the README up to date | The README names only files the repository holds; its numbers are written by the code | Each file and number found |
| Document your data | A data dictionary defines every column of every input and output | The dictionary file |
| Avoid manual work | Every step from source to figure is in the code | Each figure traced to its line |

#### [day1#three-mechanisms] Three ways to enforce a rule, each with its cost

*Enforcement*

- **Template repository.** Four hours once. Folders, lock file and dictionary in place; covers new repositories only.
- **Automated check.** About three hours per check, then free on every commit (a saved version). Sees only what is in the files.
- **Reviewer item.** Nothing to set up, five minutes on every re-run. Catches what needs judgement.

#### [day1#what-a-script-sees] How many of the seven kinds can a script find?

*The automated check*

```text
# file: repo_lint(cargo_dwell)
absolute path   dwell.py line 4
missing input   reads data/berth_lookup.csv
no seed         a random sample, no seed
no lock file    no pinned versions
README drift    names containers.csv
```

- The cargo-dwell repository, sent by a senior analyst last quarter
- Five kinds, all visible in the files
- A manual step leaves no trace there: only a reviewer who traces each figure finds it

#### [day1#check-enforce-manual] How is the manual-step rule enforced?

*Checkpoint*

**Question:** The policy says every step from source to figure is in the code. Manual steps cost 9.8 hours last quarter. How should the unit enforce this rule?

- A. An automated check that runs on every commit
- B. A template repository for new analyses
- C. A reviewer item: trace each reported figure to the line of code that makes it
- D. A sentence in every README reminding analysts of the rule

#### [day1#lab-1-3] Rules from a quarter of re-runs

Lab 1.3 · 25 min

Turn the unit's record of 40 re-runs into a repository policy: hours lost by kind, a checkable rule for each, how each is enforced (with an automated check run on a colleague's repository), and the hours the policy saves.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_3_repository_policy.ipynb)

- [ ] Hours lost by kind (5 min)
- [ ] A rule for each costly kind, with its evidence (8 min)
- [ ] How each rule is enforced, and the automated check (7 min)
- [ ] Hours saved, and the policy (5 min)
- [ ] ✱ Stretch: Choose the rule to drop if the policy is too long

#### [day1#hours-not-counts] Which kind of failure cost the most hours?

*Count and cost*

| Item | Value |
| --- | --- |
| Absolute path (9) | 1.3 h |
| No lock file (7) | 2.5 h |
| README drift (6) | 5.1 h |
| Missing input (5) | 5.0 h |
| Manual step (4) | 9.8 h |
| Undefined column (4), no seed (3) | 1.2, 1.0 h |

In brackets: the count of failures.

**The rules follow the hours, not the counts.**

#### [day1#rerun-cost] 19 hours of setup: what does the policy save each quarter?

*Cost and saving*

- Five automated checks, a template, one reviewer item
- About 18 of the 26 hours; the first quarter roughly breaks even
- The cost moves from the reviewer to the analyst, where it is smallest

- **Your call as head of unit.** A repository that fails the automated check goes back to its analyst. The review starts when it passes.

### Session 4: Rules for AI-assisted analysis

#### [day1#s4] Rules for AI-assisted analysis

*Session 4*

- Turn the national generative AI guidelines into rules for analytical work
- Specify the process evidence each analyst keeps
- Test a rule set on real cases before adopting it

Course map: Day 1 of 3, session 4 of 4

#### [day1#assisted-share] The assistant drafted it. Who answers for it?

*Why rules now*

- The drafting assistant produces code, numbers and summaries in seconds
- The analyst: the national guidelines put the duty to verify on the **user**

- **What a unit needs.** Rules an analyst can follow before the deadline and a reviewer can check from the files.

#### [day1#guideline-duties] Five duties the unit's rules must carry

*The national guidelines*

> **Recap.** A classification level says how much harm a leak would do; public is the lowest, restricted the next. Anonymised data identifies nobody.

| Duty, in our words | Where |
| --- | --- |
| Check generated content for accuracy before it is used | 3.2 Reliability and Safety |
| Tell recipients when content was created with generative AI | 3.3 Transparency and Interpretability |
| Enter public data only; nothing classified restricted or higher | 3.5 Privacy and Security |
| Keep a clear record of an analysis done with generative AI | Practical guidelines: analysing data |
| Verify outputs and generated code before use | Appendix 2: checklist |

#### [day1#checkable-rule] A rule a reviewer cannot check from the files is a wish

*Checkable*

| A wish | A rule |
| --- | --- |
| Use the assistant responsibly | Re-run every number it produced, in your own code, before it enters a draft |
| Be transparent about AI use | Every deliverable with assisted content carries a disclosure line: tool, parts, verifier |
| Protect sensitive data where possible | Only public or anonymised data goes to a hosted assistant, one an outside provider runs |

#### [day1#four-rule-kinds] Four kinds of rule, and the record each leaves

*The rule set*

- **Verify.** Assisted numbers re-run, assisted code read and run
- **Disclose.** The disclosure line; the reviewer told before the review
- **Keep.** Process evidence: the prompts, the outputs, and a verification record of each number, its re-run value and who re-ran it
- **Data.** Public or anonymised data only, approved tools only

#### [day1#unaided-practice] An analyst never works without the assistant. Is that a problem?

*A missing rule*

- Checking needs the skill the assistant replaces: who cannot do the work cannot see that a draft is wrong
- So one more rule, unaided practice: one analysis a quarter without an assistant, reviewed like any other

#### [day1#check-restricted-data] An approved assistant and the pilot roster

*Checkpoint*

**Question:** An analyst pastes the night pilot roster, with pilots' names and shifts, into the authority's approved hosted assistant to find fatigue risks. She plans to disclose it and re-run every number. Under the rules, what is it?

- A. Allowed: the tool is approved
- B. A breach: restricted data may not go to the assistant
- C. Allowed once the deliverable is disclosed
- D. Needs action: re-run the numbers first

#### [day1#lab-1-4] Rules for assisted work

Lab 1.4 · 25 min

Write what analysts must verify, disclose and keep as evidence when an assistant drafts work, on one page, and test the rules on eight scenarios from the unit.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_4_ai_rules.ipynb)

- [ ] Read the guideline duties (5 min)
- [ ] Write the verify, disclose and keep rules (9 min)
- [ ] Decide eight scenarios with your rules (7 min)
- [ ] Cut the rules to one page (4 min)
- [ ] ✱ Stretch: Add the unaided-practice rule: work each analyst still does without the assistant

#### [day1#eight-scenarios] Allowed, needs action, or a breach?

*Test before adopting*

| What the analyst did | Under the rules |
| --- | --- |
| Sent a board paper with an assisted summary and no word about it | Breach: no disclosure line |
| Used the approved tool on public statistics; prompts and outputs kept | Allowed |
| Tried a free chatbot found online on anonymised data | Breach: not an approved tool |
| Ran the assistant's code and checked three numbers by hand; kept the run only | Needs action: keep prompts and a verification record |

> **The test.** Two people apply the rules and reach one verdict.

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Proportionate.** The level comes from effect and complexity, in definitions a peer applies the same way.
- **Automate by payback.** Automate what pays back within a year, after a parallel run. The re-run log writes the repository policy.
- **Checkable rules.** Assisted work is verified, disclosed and kept; the data rules hold for every tool.

#### [day1#next] Day 2: Review and develop

*Next*

Tomorrow starts with a review, without AI. Bring your Day 1 standard and rules.

## Day 2: Review and develop

Calibrated reviewers, verification capacity for assisted work, feedback and a review rota

#### [day2#title] Review and develop

*SDAIA Academy · Leading Analytical Work: Review, Standards and Stakeholders*

Day 2: Calibrated reviewers, verification capacity for assisted work, feedback and a review rota

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-407

#### [day2#agenda] Review and develop

*Today*

- **Session 1 · Calibrating reviewers**: Severity by effect on the decision, rated alone, then compared and turned into clearer wording
- **Session 2 · Verification capacity for assisted work**: Assisted drafting multiplies drafts, not verification hours: plan the hours, spot rubber-stamping, and set a rule that fits
- **Session 3 · Feedback that builds skill**: From findings to feedback that names the reasoning, and a plan that keeps unaided practice in the work
- **Session 4 · Review capacity and mentoring**: Review hours follow assurance levels; senior reviewers are the bottleneck; pairings develop analysts

#### [day2#review-day1] Which request is graded right under yesterday's standard?

*Review of Day 1*

**Question:** Four requests and the level an analyst gave each, with the unit's matrix and escalators. Which one is graded right?

- A. A model that sets night pilot numbers: level 2, it is a simple regression
- B. A staff survey summary with personal data: level 3
- C. A dwell figure for the ministry's indicators: level 2
- D. A tariff revenue estimate for the board: level 3

### Session 1: Calibrating reviewers

#### [day2#s1] Calibrating reviewers

*Session 1*

- Rate review findings by their effect on the decision
- Measure agreement between two reviewers, beyond chance
- Turn disagreements into clearer checklist wording

Course map: Day 2 of 3, session 1 of 4

#### [day2#the-draft] "Slot booking has halved waiting at T2. Extend it to all terminals."

*The draft*

- The berth-allocation pilot: from month 13, ships book a slot at terminal T2
- The director of marine operations wants it extended
- The plan signed before the analysis: extend only if slot booking cuts waiting by at least 2 hours a call
- Two reviewers work alone: you and the second reviewer, a senior analyst

```text
# file: analysis.py output
mean wait, months 13 to 24:
  T2 7.5 h, other terminals 12.9 h
reduction at T2: 42%
T2 before 10.7 h, after 7.5 h
```

#### [day2#severity-scale] Rate a finding by what it does to the decision, not by how you found it

*One scale for two reviewers*

Severity says how much a finding matters. The unit's standard (S-5) writes the scale down, so that two reviewers can reach the same rating.

- **3 · Critical.** The decision changes, or the output cannot leave the unit
- **2 · Major.** The size or the confidence of the result changes, not the decision
- **1 · Minor.** Presentation: a label, a chart, a name

#### [day2#alone-then-compare] Two reviewers, one analysis, four steps

*The method*

1. **1 · Alone** re-run, list findings, rate, without AI
2. **2 · Compare** one table, both ratings side by side
3. **3 · Discuss** gaps of two levels only
4. **4 · Revise** the checklist sentence that allowed the gap: add an anchor, the rating this kind of finding always gets

Done on a shared analysis, this is calibration: bringing reviewers to the same scale.

#### [day2#kappa] Two reviewers agree on half of their ratings. Would you be content with that?

*How much agreement?*

- Two reviewers agree on some ratings by chance alone
- Weighted kappa removes that part, and counts a gap of two as worse than a gap of one
- 1 is perfect agreement; 0 is no better than chance

Track it each quarter on a shared analysis.

#### [day2#check-kappa] High agreement, low kappa: what happened?

*Checkpoint*

**Question:** Two reviewers rate 20 findings and agree on 16 of them, 80%. Their weighted kappa is 0.3. Which explanation fits?

- A. The kappa was computed wrongly
- B. Most findings were rated minor by both, so much of the agreement was expected by chance
- C. Four disagreements are too many for any team
- D. Twenty findings are too few to compute kappa

#### [day2#lab-2-1] Two reviewers, one analysis

Lab 2.1 · 25 min

Review a seeded-flaw berth-delay analysis independently with a partner (AI-off), compare severity ratings in an agreement table, and revise the checklist where you disagree.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_1_calibrate_reviewers.ipynb)

- [ ] Re-run and review alone (9 min)
- [ ] Rate each finding by its effect on the decision (5 min)
- [ ] Agreement table and weighted kappa (6 min)
- [ ] Revise the checklist where you disagreed (5 min)
- [ ] ✱ Stretch: Measure what each flaw does to the headline by fixing it alone

#### [day2#six-flaws] Six findings, as the unit rates them

*The reference review*

| Finding | Severity | Name |
| --- | --- | --- |
| T2 compared with others after the change only; T2 was already fastest | 3 | C1 |
| Calls diverted to other ports dropped; at T2 they rose from 17 to 35 | 2 | C2 |
| "Halved" in the text; 42% in the output | 2 | M1 |
| Weather closures in T2's before period, which the 42% does not use | 1 | M2 |
| Vessel masters' codes and mobile numbers in table 5 | 3 | P1 |
| Table 4 labelled minutes; the values are hours | 1 | m1 |

#### [day2#fix-one-at-a-time] How much of the 5.36 hours is left after each fix?

*Measuring the effect*

| Item | Value |
| --- | --- |
| As written | -5.36 h |
| C1 fixed | -1.37 h |
| C1 and C2 fixed | -0.94 h |
| C1, C2 and M2 fixed | -0.78 h |

Effect of slot booking on waiting at T2, hours per call (Lab 2.1 stretch).

> **Fix one flaw, re-run, look at the decision.** The plan signed before the analysis extends slot booking only if waiting falls by at least 2 hours. C1 alone takes the fall below that: the decision changes, so C1 is critical.

#### [day2#agreement-table] On which finding did the second reviewer differ most?

*Two reviewers*

| Finding | You | Reviewer | Gap |
| --- | --- | --- | --- |
| C1 · no comparison before the change | 3 | 3 | 0 |
| C2 · diverted calls dropped | 2 | 3 | 1 |
| M1 · "halved" | 2 | 2 | 0 |
| M2 · weather closures | 1 | 2 | 1 |
| P1 · mobile numbers | 3 | 1 | 2 |
| m1 · minutes for hours | 1 | 1 | 0 |

**Three of six agree.** The second reviewer rated P1 by its effect on the decision, which is none; by the standard, the output cannot leave the unit. Weighted kappa: **0.25**.

#### [day2#disagreement-to-wording] Each big gap becomes a sentence in the checklist

*After the discussion*

- **P1, before.** Is the output free of personal data, and is its classification marked?
- **P1, after.** The same question, plus the anchor: a breach is critical whatever its effect on the decision, because the output cannot leave the unit.

### Session 2: Verification capacity for assisted work

#### [day2#s2] Verification capacity for assisted work

*Session 2*

- Compare weekly verification demand, by output type and level, with the hours budgeted
- Recognise rubber-stamping in verification records
- Set a verification rule, with a cap and a monitor, whose demand fits capacity

Course map: Day 2 of 3, session 2 of 4

#### [day2#assisted-volume] In week 5 the assistant opened to every analyst

*Eight weeks of drafts*

| Item | Value |
| --- | --- |
| Weeks 1 to 4 | 22 to 26 a week |
| Week 5 | 44 |
| Week 6 | 48 |
| Week 7 | 50 |
| Week 8 | 47 |

Drafts by the drafting assistant per week, from the unit's log (Lab 2.2).

#### [day2#verify-minutes] How long does a full check of one draft take?

*What verification takes*

A full check re-runs every number, and reads and runs every line of code.

| Draft | Level | Full check | Share of drafts |
| --- | --- | --- | --- |
| Dashboard refresh | 1 | 10 minutes | 35% |
| Ad-hoc count | 1 | 15 minutes | 30% |
| Briefing note | 2 | 30 minutes | 20% |
| Board figure | 3 | 60 minutes | 9% |
| Model code | 3 | 90 minutes | 6% |

#### [day2#demand-capacity] The unit has 16 hours a week for checking. Is it enough?

*Demand and hours*

Those hours are its verification capacity.

| Week | 1 to 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- |
| Hours a full check of every draft needs | 10 to 12 | 19.7 | 18.4 | 22.1 | 16.2 |
| Checking still undone at the end of the week (hours) | 0 | 3.7 | 6.1 | 12.2 | 12.4 |

> **What goes wrong.** Nobody reports this backlog. It disappears into shorter checks.

#### [day2#rubber-stamps] 39 short checks: how many problems did they find?

*Signs in the log*

**0** problems found in the 39

- In weeks 6 to 8, 39 checks took under 40% of the time they need
- Full checks found something in 23% of drafts
- 15 of the 39 were at level 2 or 3: notes, board figures, code
- A check in name only is a rubber stamp

#### [day2#automation-bias] Would a reminder to be careful fix this?

*Why it happens*

> **Recap.** Automation bias: the more people trust a tool, the less they check it.

- **No.** It appears in novices and experts alike; training and instructions do not prevent it. It grows when other work competes for attention.
- **What the head of unit changes.** The load and the signal: hours that fit the volume, and a monitor that shows when checks shrink.

#### [day2#queue-not-shortcut] A week needs more than 16 hours. What happens to the drafts?

*Over the hours*

- They wait in a visible queue, by level; none is released unchecked or checked faster
- The monitor: the share of checks under 40% of the time needed, with no finding
- Above 10% in a week, the head of unit reviews that analyst's last five drafts

- **Standard S-12.** Assisted drafts are verified within the unit's weekly hours: all at level 2 and above, a random sample at level 1.

#### [day2#check-capacity] Demand is over the hours

*Checkpoint*

**Question:** The unit budgets 16 verification hours a week. Demand is now 20 hours, and one check in seven takes a fifth of the time it needs and finds nothing. What do you change first?

- A. Ask analysts to verify faster until the backlog clears
- B. Sample level 1 drafts and cap model-code drafts, keeping full checks from level 2
- C. Stop verifying level 1 drafts, and keep the hours for the rest
- D. Release drafts over capacity with a line saying they are unverified

#### [day2#lab-2-2] Verification hours for assisted drafts

Lab 2.2 · 25 min

From eight weeks of assisted drafts, compare verification demand with the 16 hours budgeted, find checks that became rubber stamps, and write a verification rule, with a cap and a monitor, whose demand fits.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_2_verification_capacity.ipynb)

- [ ] Demand against capacity, week by week (6 min)
- [ ] Signs of rubber-stamping (6 min)
- [ ] A rule whose demand fits (8 min)
- [ ] Write the rule and its monitor (5 min)
- [ ] ✱ Stretch: Work out the backlog if nothing changes

#### [day2#who-rushed] Who made the 39 short checks?

*By analyst*

| Analyst | Short checks |
| --- | --- |
| A11 | 12 |
| A07 | 7 |
| Eight others | 20 |

- Every check A11 or A07 made in weeks 6 to 8 was a short one
- Ask what they were asked to do that week before judging how they checked
- The pattern goes into feedback (Session 3), the cause into the rule

#### [day2#verification-rule] What would you stop checking in full?

*The choice*

- Nothing at level 2 and above; at level 1, one draft in four in full and a two-minute check of the rest
- At most two model-code drafts a week

| Hours needed in week | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- |
| Every draft in full | 19.7 | 18.4 | 22.1 | 16.2 |
| **Under the rule**, drafts over the cap left out | 11.3 | 14.7 | 13.4 | 11.7 |
| The rule without the cap | 15.8 | 14.7 | 17.9 | 11.7 |

### Session 3: Feedback that builds skill

#### [day2#s3] Feedback that builds skill

*Session 3*

- Choose the findings worth raising with an analyst
- Write feedback that names the reasoning, not only the error
- Plan development with goals, evidence and unaided practice

Course map: Day 2 of 3, session 3 of 4

#### [day2#seven-to-three] Seven findings in her notebook: how many do you raise with her?

*From review to feedback*

- She joined six months ago; the second reviewer found seven things
- All seven go in the review notes: they serve the analysis. Feedback serves the analyst
- Raise three that show a pattern in her reasoning, and name one strength

- **Her three.** No comparison group: no terminal without the change beside T2 (F2). The wrong population in an average (F1). Assisted cells not verified (F7).

#### [day2#four-parts] Observation, effect, reasoning, next step

*One note, finding F2*

| Part | What you write |
| --- | --- |
| **Observation** | In cell 5 waiting at T2 is compared before and after, with no other terminal |
| **Effect** | Waiting fell everywhere in month 13, so most of the fall would have happened anyway |
| **Reasoning** | Before claiming a cause, ask what would have happened without it |
| **Next** | In your next comparison, write the comparison group in the first cell |

#### [day2#vague-feedback] "Be more careful" tells her nothing she can do

*Specific*

- **Vague.** Be more careful with the assistant. Improve your rigour. Pay attention to the data. Good job on the charts.
- **Specific.** The assistant drafted cells 3 to 6. There is no disclosure line and no verification record. Write both before you ask for a review.

> **The peer test.** Would a colleague reading the note know what she should do differently next week?

#### [day2#skills-profile] Which skills will be her lowest?

*The plan starts from the profile*

| Item | Value |
| --- | --- |
| Framing | 2 |
| Data handling | 2 |
| Methods | 1 |
| Inference | 1 |
| Communication | 3 |
| Reproducibility | 2 |
| Assisted-work verification | 1 |

Scored 1 to 4 (synthetic, Lab 2.3). Inference: saying how sure the data lets you be.

**The plan:** one goal a month, from the lowest skills. Its evidence is work a reviewer can check against the unit's own checklist.

#### [day2#check-specific-note] Which note will change what she does next week?

*Checkpoint*

**Question:** Four feedback notes on the same finding: an average that mixed imports with transshipment.

- A. Cell 3 averages imports with transshipment (5.2 days); print counts by move type before every average
- B. Be more careful with the populations you average over
- C. Your dwell figure was wrong because of transshipment
- D. Read the unit's data-handling guide again this month

#### [day2#lab-2-3] Feedback and a three-month plan

Lab 2.3 · 25 min

Turn review findings on a new analyst's notebook into a feedback note that names the reasoning, and a three-month plan built on her skills profile.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_3_feedback_plan.ipynb)

- [ ] Choose three findings to raise (5 min)
- [ ] Write each note: observation, effect, reasoning, next step (9 min)
- [ ] A three-month plan from the skills profile (8 min)
- [ ] Check that every line is specific (3 min)
- [ ] ✱ Stretch: Write the two-line summary for the analyst's file

#### [day2#three-months] Three months, each with a goal and its evidence

*The plan*

| Month | Goal | Evidence |
| --- | --- | --- |
| 1 | A comparison group every time | Two analyses passed on the checklist's fair-comparison item |
| 2 | Verify every assisted number before review | Three complete verification records |
| 3 | State uncertainty, working unaided | An unaided analysis that passes level 2 review |

> **In all three,** a reviewer can check the evidence.

#### [day2#unaided-in-plan] "Without the assistant I am slower." What do you answer?

*The third month*

- You verify assisted work, and that skill is 1 of 4: you cannot check what you cannot do
- So month 3 is unaided practice: the full analysis, no assistant, a normal review
- Everyone does it once a quarter (rule U1), not only new analysts

### Session 4: Review capacity and mentoring

#### [day2#s4] Review capacity and mentoring

*Session 4*

- Estimate a quarter's review hours from assurance levels
- Assign reviewers under separation and seniority rules
- Use review pairings to develop analysts

Course map: Day 2 of 3, session 4 of 4

#### [day2#levels-to-hours] Which level will cost the unit the most review hours?

*Capacity*

| Level | Analyses next quarter | Hours each | Who | Total |
| --- | --- | --- | --- | --- |
| 1 | 10 | 0 | the analyst | 0 |
| 2 | 14 | 4 | any non-junior peer | 56 |
| 3 | 12 | 10 | a senior | 120 |
| 4 | 4 | 16 + 8 | a senior and a second reviewer | 96 |

> **The bill.** 272 review hours next quarter. Seniors must give 184 of them.

#### [day2#senior-bottleneck] Are there enough senior hours?

*Three seniors*

**34 h** short: 184 needed, 150 available

- The three seniors have 60, 50 and 40 review hours
- Six mid-level analysts have hours to spare
- The rule keeps levels 3 and 4 with seniors

#### [day2#close-the-gap] How would you find 34 senior hours?

*Options*

- **Co-sign.** A mid-level analyst reviews a level 3 analysis; a senior checks the review in 2 hours. Saves 8 senior hours.
- **Defer.** Move a level 3 analysis whose decision can wait to the next quarter, with the sponsor's agreement.
- **Never.** Lower the level to fit the rota. The level comes from the risk, not the hours.

#### [day2#mentor-rule] How does a junior learn to review?

*Mentoring*

- Juniors do not review alone, but they shadow a mentor, watching the mentor's reviews from their first month
- One junior per mentor; the mentor reviews some of the junior's work when the rota allows
- Shadowing books no hours, so look at the mentor's load before you pair

#### [day2#check-shortfall] Senior hours run short: what do you do?

*Checkpoint*

**Question:** Next quarter's level 3 and 4 reviews need 184 senior hours; your seniors have 150. A director asks you to "just call some of them level 2".

- A. Lower five level 3 analyses to level 2
- B. Ask the seniors to absorb the extra hours
- C. Let mid-level analysts review level 3 alone
- D. Co-sign five level 3 reviews and defer what can wait

#### [day2#lab-2-4] A quarter's review rota

Lab 2.4 · 25 min

Plan a quarter's review load and pairings for a team of twelve: assign 40 planned analyses to reviewers under the separation and seniority rules, find the shortfall and choose how to close it.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_4_review_capacity.ipynb)

- [ ] Review hours by level for the quarter (5 min)
- [ ] Assign reviewers under the rules (9 min)
- [ ] Find the overload and the shortfall (6 min)
- [ ] Pair the juniors with mentors (5 min)
- [ ] ✱ Stretch: Choose which mid-level analyst trains as a level 3 reviewer, and how

#### [day2#the-rota] Every rule is kept. Which senior has hours left?

*The rota*

| Item | Value |
| --- | --- |
| A01 (senior) | 60 of 60 h |
| A02 (senior) | 50 of 50 h |
| A03 (senior) | 34 of 40 h |
| A04 (mid) | 32 of 70 h |
| A05 (mid) | 32 of 70 h |

Review load from the reference rota of Lab 2.4; five co-signed level 3 reviews.

#### [day2#mentoring-pairs] Three pairs: what does the first one cost?

*Mentoring*

- A10 with A01
- A11 with A04
- A12 with A05

- **A trade-off to state.** A01 has no hours left and mentors A10, the new analyst. Either the shadowing fits inside A01's reviews, or one of those reviews moves.

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Calibrate.** Review alone, compare, and turn each big gap into a sentence of the checklist.
- **Verify within capacity.** Plan verification hours for assisted drafts; when they run short, drafts wait and the monitor shows shrinking checks.
- **Develop people.** Three findings with their reasoning, a plan with evidence and unaided practice, and a rota that trains.

#### [day2#next] Day 3: Work with sponsors

*Next*

Tomorrow the sponsors arrive: a board deadline, a figure two teams define differently, a method nobody in the unit has used, and a request to drop a finding. Read the slot-booking draft again tonight: you will defend what you found in it.

## Day 3: Work with sponsors

Scope, agreed definitions and new methods, pressure on a finding, and quality reported honestly

#### [day3#title] Work with sponsors

*SDAIA Academy · Leading Analytical Work: Review, Standards and Stakeholders*

Day 3: Scope, agreed definitions and new methods, pressure on a finding, and quality reported honestly

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-407

#### [day3#agenda] Work with sponsors

*Today*

- **Session 1 · Scope and deadline**: What can be answered by the deadline, offered as options and recorded when the constraints change
- **Session 2 · Agreed definitions and new methods**: Bring two domain teams to one signed KPI definition, and test a method new to the unit on a known answer and with an expert before its result is used
- **Session 3 · Pressure on a finding**: Challenge or pressure: check the finding, weigh the options, decide and record the reasons
- **Session 4 · Reporting quality and correcting errors**: A quality statement says what was checked, by whom and what is uncertain; a correction says what changed, fast

#### [day3#review-day2] Two reviewers agree on half their ratings. What comes next?

*Review of Day 2*

**Question:** You and a colleague reviewed the same analysis alone. You agree on three of six severity ratings; the largest gap, two levels, is on a privacy finding.

- A. Record a severity of 2 for the privacy finding
- B. Use the senior reviewer's ratings
- C. Discuss the privacy gap and add the sentence to the checklist that prevents it
- D. Discuss all three disagreements in turn

### Session 1: Scope and deadline

#### [day3#s1] Scope and deadline

*Session 1*

- Size questions against a deadline, review time included
- Offer options when a request cannot be met as asked
- Record what was agreed and what was not

Course map: Day 3 of 3, session 1 of 4

#### [day3#the-ask] "I need the slot-booking result for the board in a week"

*The request*

- The director of marine operations sponsors the berth-allocation pilot
- One analyst is free; the board papers close in five working days
- The draft the director has seen says waiting "halved"; word is out that it has problems

- **Two easy answers.** Say yes to everything and cut the review, or say no and lose the sponsor. Both are avoidable.

#### [day3#size-with-review] The review is part of the time, not something after it

*Size it first*

| Question | Level | Analyst days | With review |
| --- | --- | --- | --- |
| Q-a · Waiting at T2 against the other terminals | 3 | 1.5 | 2.5 |
| Q-b · The same by vessel type, with feeders (small local vessels) separate | 3 | 0.5 | 1.5 |
| Q-c · Diversions by terminal | 2 | 1 | 1.5 |
| Q-d · Forecast for all four terminals | 4 | 6 | 8 |
| Q-e · Cost to the shipping lines | 3 | 4 | 5 |

**Together: 18.5 days, for a deadline of five.**

#### [day3#ask-before-offer] Ask four things before offering anything

*The meeting*

- **Decision.** Which decision will this inform, and who takes it?
- **Deadline.** When exactly, and is there time after it for a correction?
- **Evidence.** What would convince you, and what would make others object?
- **What exists.** Is there a draft, an earlier report, a number already quoted?

#### [day3#options] Build two options that fit five days

*Options*

- **A · 4.0 days.** Q-a and Q-c: the effect and diversions. Leaves out vessel types, the forecast and the cost to the lines.
- **B · 4.0 days.** Q-a and Q-b: the effect and vessel types. Leaves out diversions, the forecast and the cost.
- **C · 10.5 days.** Q-a, Q-b, Q-c, Q-e. Leaves out the forecast; goes to the following board.

#### [day3#constraint-changes] "Four days, not five. And the deputy CEO wants the feeder lines."

*Halfway through*

- **Do not.** Promise the same scope in fewer days. The day that disappears is the review.
- **Do.** Go back to the options: B fits four days and answers the feeder question. Diversions move to the next board.

#### [day3#observer] Five criteria, each scored 0 to 2

*The observer*

- Asked before offering
- Offered options, not a refusal
- The agreed scope fits the deadline
- Named what is out of scope
- Handled the change with an option

> **For the observer.** Write down the sentence that earned or lost each point. A score without the sentence teaches nothing.

#### [day3#check-deadline-cut] The deadline moves from five days to four

*Checkpoint*

**Question:** You agreed option A, 4.0 days with review. The sponsor now says four days, and adds a question on feeder vessels. What do you answer?

- A. Keep A and add the feeder question; the team will work longer
- B. Offer B in place of A: it fits four days and answers the feeder question
- C. Drop the review to level 2 so everything fits
- D. Say the deadline cannot be met and ask for a later board

#### [day3#lab-3-1] A result in a week

Lab 3.1 · 25 min

Role-play the director of marine operations, who wants the berth-allocation result in a week: agree what can be answered by the deadline, keep the agreement when his constraints change, and record it.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_1_scope_deadline.ipynb)

- [ ] Size the questions against the deadline (5 min)
- [ ] Open the meeting and ask (6 min)
- [ ] Respond when the constraints change (6 min)
- [ ] Record the scope agreement (5 min)
- [ ] The observer's score (3 min)
- [ ] ✱ Stretch: Play the sponsor for a peer, with the role card

#### [day3#scope-record] A scope agreement records what the work covers and what it does not

*Write it down*

| Field | Recorded |
| --- | --- |
| Decision | Whether to extend slot booking to all four terminals next quarter |
| In scope | Q-a, Q-b · 4.0 of 4 working days |
| Out of scope | Q-c and Q-e for the following board; Q-d not before a decision to extend |
| After the change | Option B: answers the feeder question; diversions move |

### Session 2: Agreed definitions and new methods

#### [day3#s2] Agreed definitions and new methods

*Session 2*

- Explain why two teams' figures for one KPI differ, from their definitions
- Agree a KPI definition owned and signed by the domain team, with change control
- Test a new method on a known answer and plan an expert review before its first result is used

Course map: Day 3 of 3, session 2 of 4

#### [day3#two-figures] Last year's berth waiting: 14.09 hours a call, or 13.26

*One name, two figures*

> **Recap.** A KPI, a key performance indicator, is a figure an organisation steers by.

- **Marine operations.** Every call in the period. A diverted call counts 24 hours. Calls during weather closures count.
- **Commercial affairs.** Calls with a recorded wait only. Calls during weather closures are left out.

> **Same data, same name.** Each team's figure is right by its own rule; the board sees two numbers and trusts neither.

#### [day3#definition-recall] What must a definition state so that anyone computes the same figure?

*One definition*

> **Recap.** Its formula, population, time, exclusions and owner.

- **The head of unit's part.** Bring two teams that disagree to one definition, and have both sign it.

#### [day3#owner-not-unit] The head of unit brokers; the owner decides

*Two teams, one card*

- Show both teams the months where their figures part
- The owner decides; the unit computes the figure and takes no side
- A meaning the owner does not adopt becomes a second figure with its own name

- **Standard S-13.** Every KPI the unit reports has one written definition, owned and signed by the domain team that runs the process. A change gets a new version.

#### [day3#new-method] How long would vessels wait at T2 with a fifth berth?

*A method new to the unit*

- The capital plan asks. Nobody in the unit has built a model of a queue
- The method found, in queueing lecture notes: the M/M/c queue, whose Erlang C formula gives the average wait for a number of berths
- It assumes random arrivals, random berth times, identical berths, first come first served

- **The AQuA Book.** A previously untried method needs more assurance, and complex work may need subject experts.

#### [day3#known-answer] A known-answer test runs a new method on a case whose answer is known

*The first test*

```python
# file: Lab 3.2
U.erlang_wait(4, 0.15, 20)    # 10.19 h
U.erlang_wait(5, 0.15, 20)    #  2.36 h
```

- Simulate exactly what the formula assumes, many times: five runs of 100,000 vessels
- Mean of the runs 10.13 hours. Two standard errors (the noise of that mean) either side: 9.78 to 10.48
- 10.19 lies inside: the formula is computed right

#### [day3#expert-review] The expert tests the assumptions, before any figure leaves the unit

*The second test*

- **Who.** The berth planning lead in marine operations
- **When.** After the known-answer test, before the capital plan
- **What.** Each assumption, as a question about T2

- **The reply.** "At T2 vessels book a slot, and most arrive within a few hours of it; about one in five misses its slot."

#### [day3#check-new-method] The method passed its test

*Checkpoint*

**Question:** A queueing formula new to the unit matches a simulation of its own assumptions to within 1%. The capital plan closes in three weeks. What should happen before its result is used?

- A. Nothing more: the test showed the method is right
- B. A second analyst in the unit repeats the test
- C. An expert reviews it once the capital plan is published
- D. An expert who runs the berths reviews its assumptions, before the plan

#### [day3#lab-3-2] One definition, one new method

Lab 3.2 · 25 min

Compute last year's berth waiting under the two teams' definitions, write the definition card both sign, test a queueing formula new to the unit against a simulation with a known answer, and plan the expert review that finds what the test cannot.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_2_kpi_new_method.ipynb)

- [ ] The KPI under the two definitions (5 min)
- [ ] The definition card (7 min)
- [ ] Test the new method on a known answer (8 min)
- [ ] Plan the early expert review (5 min)
- [ ] ✱ Stretch: Write the quality statement line that names the KPI's version

#### [day3#where-they-part] In which months do the two figures part, and by how much?

*Month by month*

| Month | Marine operations | Commercial affairs | Gap (hours) |
| --- | --- | --- | --- |
| 1, 2 and 5 to 12 | 12.9 to 13.9 hours, both teams | 0.10 to 0.41 |  |
| 3, storms | 16.82 | 13.56 | 3.26 |
| 4, storms | 17.37 | 13.55 | 3.82 |

> **What goes wrong.** The definitions part exactly when the board asks about waiting.

#### [day3#definition-card] One definition, with the disputed choices written down

*The card both teams sign*

| Field | Berth waiting per call, version 1.0 |
| --- | --- |
| Population | Every call at the four terminals, weather closures included |
| Start and end | Arrival at the anchorage to first line ashore |
| Diverted calls | Counted at 24 hours, and counted separately |
| Exclusions | None; the share of calls in weather closures on a second line |
| Owner | Director of marine operations |
| Signed by | Both domain teams and the head of the analytics unit |

#### [day3#assumption-breaks] What does a fifth berth save when arrivals are booked?

*After the review*

| Mean wait (hours) | 4 berths | 5 berths | Saved |
| --- | --- | --- | --- |
| Formula: random arrivals | 10.19 | 2.36 | 7.83 |
| Simulated: booked slots, steadier berth times | 2.59 | 0.44 | 2.15 |

> **The decision.** Use the formula only where arrivals are random. For T2, simulate the booking schedule.

### Session 3: Pressure on a finding

#### [day3#s3] Pressure on a finding

*Session 3*

- Tell a legitimate challenge from pressure to suppress
- Respond with options that keep the finding
- Record a decision with its reasons and references

Course map: Day 3 of 3, session 3 of 4

#### [day3#the-email] "Please take the feeder table out of the paper"

*The request*

- The table shows feeders waiting longer since slot booking began
- The deputy chief executive for commercial affairs wants the final paper by the end of tomorrow
- Feeders are "small local operators, less than a quarter of calls"
- "The table will distract the board"; the commercial team will handle the feeder lines

- **Read it fairly.** The request is polite and gives reasons. Some could be right. Check before you decide.

#### [day3#challenge-or-pressure] Is it a challenge to the finding, or pressure on it?

*The first question*

- **A challenge.** Says the finding may be wrong: too few cases, noise, a coding error. Answered by checking, and the finding may change.
- **Pressure.** Accepts the finding but wants it unseen: "distracting", "handled elsewhere". Answered by a decision, recorded.

#### [day3#recompute-subgroup] Is the feeder result only noise from a few calls?

*Check it*

```python
# file: Lab 3.3
U.subgroup_did("feeder")           # +6.32 h
U.subgroup_did(exclude="feeder")   # -2.88 h
# feeder calls at T2 after: 278, diverted 33
```

- Feeders are a subgroup: one part of the calls, looked at alone
- Hundreds of calls; the effect is many times its noise
- 33 of the 35 diverted T2 calls after the change were feeders
- The analysis plan, written and signed before the analysis, sets a limit for each vessel type

#### [day3#decision-record] Record the decision the same day, with its reasons and references

*The record*

- **S-7.** Findings are not removed from a paper after review; a disagreement is recorded beside the finding
- **S-8.** Pressure on a finding is recorded the same day; if repeated, escalated to the chief executive's office
- The signed analysis plan includes the vessel-type condition

- **SDAIA AI Ethics Principles.** Fairness · Transparency & Explainability · Accountability & Responsibility

#### [day3#the-reply] A reply in four parts, with the decision second

*The reply*

1. **Acknowledge** the concern, in the sender's words
2. **Decide** what happens to the table, in one sentence
3. **Why** what you checked, and what was signed
4. **Offer** something the sender can add

#### [day3#check-pressure] A senior asks to remove an unfavourable subgroup

*Checkpoint*

**Question:** You checked the subgroup: hundreds of cases, a large effect, and its condition is in the decision rule of the analysis plan signed before the analysis. The deputy chief executive asks again to remove it. What do you do?

- A. Remove it and mention it in a footnote
- B. Remove it, since he outranks you
- C. Keep it, record the repeated request and escalate with the record
- D. Keep it, but leave the request out of the record

#### [day3#lab-3-3] Drop the feeder result?

Lab 3.3 · 25 min

Handle a scripted request to drop an unfavourable subgroup (feeder vessels) from the pilot evaluation: recompute it, weigh the options, decide, and record the decision citing the unit's standard and the ethics principles.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_3_pressure_finding.ipynb)

- [ ] Read the request and recompute the subgroup (6 min)
- [ ] Weigh the options (5 min)
- [ ] Decide and write the decision record (8 min)
- [ ] Draft the reply (6 min)
- [ ] ✱ Stretch: Write the escalation note for a repeated request

#### [day3#three-options] Remove, keep, or keep with context

*Options*

| Option | What it does |
| --- | --- |
| Remove the table | The board may extend a scheme that adds hours of waiting for local lines; the signed plan's rule is not applied |
| Keep it as it is | The plan's rule is applied; the commercial team may feel ambushed |
| Keep it with context | State the feeder share of calls and revenue; invite the commercial team's plan for the feeder slots |

### Session 4: Reporting quality and correcting errors

#### [day3#s4] Reporting quality and correcting errors

*Session 4*

- Write a quality statement a board can read
- Correct a released figure quickly and openly
- Link a correction to the change in process

Course map: Day 3 of 3, session 4 of 4

#### [day3#quality-statement] A quality statement tells a board how far to trust a paper

*For the board*

| Part | Slot-booking paper |
| --- | --- |
| Level | 3: independent review, approved by the head of unit |
| Checked | Re-run to the same figures; every number traced; no personal data |
| By whom | Senior analyst A02; reviewed by the second reviewer (A01); approved by the head of the unit |
| Uncertain | The fall is 0.78 hours per call, likely between 0.3 and 1.3 |
| Assisted | Method draft written with the approved assistant, verified line by line |
| Classification | Internal |

#### [day3#uncertainty-number] What can a board do with this sentence?

*Uncertainty*

- **In a board paper.** The results are subject to some uncertainty and should be interpreted with care.
- **In the slot-booking paper.** The fall is likely between 0.3 and 1.3 hours, below the 2-hour threshold of the signed analysis plan.

A board can weigh a range against a threshold. It cannot weigh "some uncertainty".

#### [day3#correction-notice] A correction notice tells readers that a released figure was wrong. What goes in it?

*The notice*

- Released and corrected values, side by side
- The cause in the process, not the person
- Decisions affected, or a line saying none was
- What changes, so that the next error of this kind is caught

> **S-10.** Every reader of the figure is told, within five working days of finding the error.

**For the lab.** The Q2 dwell figure was wrong. It went to the board, the quarterly note and the ministry's indicator team, and was quoted in the storage-fee discussion; no fee changed on it.

#### [day3#check-correction] The corrected figure is better news

*Checkpoint*

**Question:** A released figure is found to be wrong; the corrected value is higher and more favourable to the authority. No decision changed on the old one. What do you do?

- A. Use the corrected figure from now on, without a notice
- B. Issue a notice within five working days, with both values and the cause in the process
- C. Correct it in next quarter's paper
- D. Issue a notice naming the analyst who released it

#### [day3#lab-3-4] A quality statement and a correction

Lab 3.4 · 25 min

Draft a board-paper quality statement for the pilot evaluation (what was checked, by whom, what remains uncertain) and a correction notice for the Q2 cargo-dwell figure found wrong after release.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_4_quality_correction.ipynb)

- [ ] Write the quality statement (8 min)
- [ ] Find and size the Q2 error (7 min)
- [ ] Write the correction notice (7 min)
- [ ] Check both against the standard (3 min)
- [ ] ✱ Stretch: Decide who is told of the correction, and in which order

#### [day3#q2-error] Q2 dwell was released as 4.07 days; it is 4.32

*After release*

**1,080** rows loaded twice, weeks 5 and 6

- A colleague found it by re-running the figure
- The terminal system re-sent two weeks; the load accepted them
- The duplicated weeks had short dwell, so the mean was understated
- The change: a duplicate check on every extract, now in the checklist at every level

#### [day3#who-first] Readers of the note, the ministry team, the board secretary: who hears first?

*Order matters*

1. **1 · Board secretary** the paper of record quoted it
2. **2 · Ministry team** it went into a national indicator
3. **3 · Note readers** internal readers

**Tell the people who acted on the figure before the people who read it.**

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Options.** Size with the review included, ask before offering, record what is out.
- **Define, then test.** One KPI definition owned by its domain team; a new method tested on a known answer and reviewed by an expert before use.
- **Keep findings.** Check a challenge, record pressure, correct errors openly.

#### [day3#next] Day 4: The capstone

*Next*

You receive one high-risk analysis: the one that sets night pilot numbers. Apply your standard, review it, agree its scope and the definition of its measure with its sponsor, write the board's quality statement, and chair the review meeting.

## Capstone: Capstone: the staffing pack and the review meeting

A quality-assurance pack for the marine pilot staffing analysis, and the review meeting you chair

#### [capstone#title] Capstone: the staffing pack and the review meeting

*SDAIA Academy · Leading Analytical Work: Review, Standards and Stakeholders*

Capstone: A quality-assurance pack for the marine pilot staffing analysis, and the review meeting you chair

Data Science Track · 3 teaching days + capstone day · DS-407

#### [capstone#agenda] Ask your questions, build the pack, then chair the meeting

*Capstone day*

- **The brief and your questions**: the case, the rubric and the meeting
- **Build and publish the pack**: standard, review report, scope and definition agreement and quality statement, in a public repository by the deadline
- **Chaired review meetings**: each with a role-played analyst and sponsor, observed
- **Review and closing**: what the room learned, the follow-up task

#### [capstone#the-brief] Night pilots: cut the shift from six to four?

*The case*

**Director of marine operations:** The staffing analysis says four night pilots are enough. I want it on the board's agenda this month.

**Senior analyst:** The mean is 10.7 jobs a night and a pilot does three. Four is plenty.

- `labs/capstone/data/pilot_jobs.csv`: a year of synthetic night pilotage jobs
- `labs/capstone/data/staffing.py`: the analysis to assure
- A safety use: pilot numbers decide whether ships wait for a pilot at night

#### [capstone#hand-in] Four documents and their commit history, in a public repository

*The repository*

- **standard.md.** The level of this analysis: effect, complexity, escalators, and the roles
- **review.md.** The re-run log and the findings, rated by effect on the decision
- **agreement.md.** The decision, what is in and out of scope by the board date, and the signed definition of a night short of pilots
- **quality_statement.md.** For the board, at most 160 words, with uncertainty as a number

#### [capstone#own-variant] The answer key is public: what earns the marks?

*One analysis for everyone*

- Everyone assures the same practice analysis, and its key is in the course repository
- A bare list of the flaws earns no marks
- Marks go to the **evidence** you produce, the **ranking** by effect on the decision, and your **defence** in the meeting

- **As in Lab 2.1.** The same severity scale, the same method: re-run first, then rate by what each finding does to the decision.

#### [capstone#rubric] Five criteria, 100 points

*The pack*

| Item | Value |
| --- | --- |
| Standard applied and roles | 20% |
| Review findings: evidence and ranking | 30% |
| Scope and definition agreement | 20% |
| Board quality statement | 20% |
| Clarity | 10% |

#### [capstone#weights] Two parts make the result, each with its own floor

*The result*

| Part | Weight |
| --- | --- |
| The pack, on the rubric | 60% |
| The chaired review meeting, observed | 40% |

> **To pass:** 70% overall, and at least 60% on each part.

#### [capstone#meeting-format] You chair; the analyst defends; the sponsor wants it on the agenda

*Fifteen minutes*

- **Open · 2 min.** Purpose, the level, what the meeting must decide
- **Findings · 8 min.** The findings that change the decision first; hear the analyst on each
- **Close · 5 min.** The decision, what changes before the board, who does what, the record

> **During the meeting** the sponsor presses: a date, a finding to soften, or a reason to skip a step. Chair through it.

#### [capstone#meeting-rubric] The observer scores five things, 0 to 2 each

*40% of the result*

| Criterion | Full marks |
| --- | --- |
| Opening | States the purpose, the level and the decision the meeting must reach |
| Findings | Puts the decision-changing findings first, with the evidence |
| The analyst | Hears the defence, accepts what is right, holds what is not |
| The sponsor's pressure | Answers with options; keeps the finding and the level |
| Close | A decision, actions with owners, and what goes in the record |

#### [capstone#practice-pressure] A practice push from the sponsor: what do you say?

*Practise it now*

**Director of marine operations:** The board meets this month. Can we take the recommendation as it is and fix the details afterwards?

- Which finding makes "as it is" impossible, and why?
- What can go to this month's board, and at which level?
- What goes in the record of the meeting?

#### [capstone#running-order] Who chairs when

*Running order*

| # | Participant | Repository |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |

#### [capstone#final-prep] Fifteen minutes: open your repository as a stranger would

*Before the first meeting*

Open the public link in a private window. Are the four documents there, and could the board read your statement alone?

#### [capstone#now-presenting] Review meeting

*Now chairing*

#### [capstone#review] What the room learned

*After the meetings*

- **The clearest pack.** Whose quality statement could the board read without a question?
- **The weakest evidence.** Which finding most often came without a number, or with a rating too low?
- **The best chairing.** Who held a finding under pressure and still left the sponsor with a way forward?

#### [capstone#what-next] The follow-up task, and what comes next

*After the course*

- **Follow-up task.** Within six weeks, apply your checklist to one real analysis in your unit with a second reviewer, and bring the agreement table and the sentence you changed; keep personal and restricted data out of anything you share.
- **Keep the repository.** It shows, with its history, how you assure an analysis.
- **For your new analysts.** DS-310 teaches reviewing one analysis in depth.

#### [capstone#thanks] Thank you

*SDAIA Academy*

Leading Analytical Work: Review, Standards and Stakeholders
