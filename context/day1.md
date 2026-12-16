---
course: "Leading Analytical Work: Review, Standards and Stakeholders"
code: "DS-407"
version: "2027.2.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-407/slides/day1.html"
---

# Leading Analytical Work: Review, Standards and Stakeholders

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

#### [day1#the-unit] Twelve analysts, four sponsors, and no shared rule for checking

*The case*

- **A fictional port authority**: four terminals, marine pilots and tugs, a board that decides tariffs and capital
- The analytics unit serves marine operations, commercial affairs, finance and staffing
- Three senior analysts, six mid-level, three juniors
- More and more drafts start with the unit's **drafting assistant**

- **You are the head of the unit.** Your job is no longer to review one analysis well: it is to make every analysis reviewed well enough, by someone, on time.

### Session 1: Assurance proportionate to risk

#### [day1#s1] Assurance proportionate to risk

*Session 1*

- Explain the four assurance roles and why the assurer is independent of the analyst
- Grade a request by the effect of an error and the complexity of the work
- Assign an assurance level with a matrix a peer applies the same way

Course map: Day 1 of 3, session 1 of 4

#### [day1#log-shows] The errors readers found came from work checked too little for its use

*Last year's log*

- **5 of 10** under-assured requests had an error found after release
- **1 of 20** of the others did

- "Under-assured": a lower level than the standard you write in Lab 1.1 requires
- A board paper on a fee change got a self-check; so did a public dwell statistic
- Two crane-downtime requests, alike in every way, got level 1 and level 3

#### [day1#four-roles] Four roles, and the assurer is never the analyst

*Who does what*

- **Commissioner.** Asks for the analysis and owns the decision it serves
- **Analyst.** Does the work and checks it first
- **Assurer.** Checks it independently, to the level required
- **Approver.** Signs off that it is fit for its use

> **From the AQuA Book.** The UK government's guide to quality analysis (2025 edition) names these four roles and requires the assurer to be independent of the analyst; the degree of separation grows with the importance of the output.

#### [day1#risk-two-axes] Assurance grows with the effect of an error and the complexity of the work

*Proportionate*

| effect \ complexity | low | medium |
| --- | --- | --- |
| high | high | 3 |
| 3 | 4 | medium |
| 2 | 2 | 3 |
| low | 1 | 1 |
| 2 |  |  |

The reference matrix of Lab 1.1. Business risk is the effect of an error and its likelihood; complexity raises the likelihood.

#### [day1#four-levels] Each level names who checks, who re-runs and who signs

*The levels*

| Level | Assurer | Re-run | Approver |
| --- | --- | --- | --- |
| **1** Self-check | The analyst, with the checklist | By the analyst | The requester's manager |
| **2** Peer review | Another analyst of the unit | By the reviewer | A senior analyst |
| **3** Independent review | A senior analyst who took no part | By the reviewer, from the repository | The head of the unit |
| **4** Second opinion | A senior analyst and a second reviewer | By both | Head of unit and requesting director |

#### [day1#escalators] Two uses add a level, whatever the matrix says

*Escalators*

- **Public release.** The figure leaves the authority: a bulletin, a ministry indicator, a regulator's return. A published error cannot be quietly corrected.
- **Safety use.** The result sets safety staffing (pilots on duty), a navigation limit or a safety rule. The effect of an error falls on people, not on a budget.

> **Personal data** does not raise the level. It adds a check by the data protection officer before the output leaves the unit.

#### [day1#definitions-matter] A peer applies your words, not your intentions

*The test of a standard*

1. **1 · You grade** effect, complexity, public, safety for six new requests
2. **2 · A peer grades** the same six, alone, with your definitions
3. **3 · Compare levels** every difference points at a definition

> **What goes wrong.** "Medium effect: a moderate impact." Two readers, two levels. Write what an error would change: "an operational decision for a month or more".

#### [day1#six-requests] Six requests the unit received this month

*The six new requests*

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

#### [day1#manual-step-errors] Three errors in four came from a step done by hand

*Last year's error log*

| Item | Value |
| --- | --- |
| M2 copy sheets | 5 |
| M7 filter dates | 4 |
| M1 drop transshipment | 3 |
| M4, M8 | 2 each |
| M3, M6 | 1 each |

**18 of 24** errors last year came from eight manual steps between a source and a recurring figure

#### [day1#two-costs] A manual step costs time every run, and errors now and then

*What a manual step costs*

- **Time.** Runs a year × minutes a run, at the unit's rate of 300 SAR an hour
- **Errors.** Errors last year × the cost of one: rework, a correction, a wrong decision
- **Payback.** Cost to automate ÷ yearly cost, in months

> **The guidance.** The government Analysis Function's strategy for reproducible pipelines names removing manual steps as a way to make analysis cheaper and more reliable.

#### [day1#rank-by-payback] M2 takes the most time; M1 pays back first

*The ranking*

| Step | Time (SAR) | Errors (SAR) | To automate (SAR) | Payback |
| --- | --- | --- | --- | --- |
| M1 drop transshipment by hand | 1,200 | 18,000 | 1,800 | 1.1 months |
| M3 retype tariff totals | 600 | 12,000 | 1,500 | 1.4 |
| M7 filter dates by hand | 600 | 6,000 | 900 | 1.6 |
| M2 copy four terminal sheets | 6,500 | 4,500 | 3,000 | 3.3 |
| M8 match files by vessel name | 1,800 | 8,000 | 12,000 | 14.7 |

#### [day1#not-every-step] Two steps do not pay back within a year: they stay manual, with a check

*Proportionate again*

- **M8 · match files by vessel name.** 40 hours to automate, because names are spelled differently in the two files. Payback 14.7 months.
- **M6 · annual chart labels.** Once a year, two hours. Payback 16 months.

> **The rule.** A step stays manual only with a written check: a second person compares the matched count, or the labels, before release.

#### [day1#one-filter] In code, the hand edit becomes one line that runs the same every month

*Automating M1*

```python
# file: monthly dwell
imports = boxes[boxes.move_type == "import"]
dwell = (imports.groupby("month")
         .dwell_days.mean().round(2))
```

- Before: an analyst deleted transshipment rows in a spreadsheet
- Three times last year some were left in; twice the figure was released
- After: the definition of the figure is in the code, where a reviewer can read it

#### [day1#parallel-run] Ten months agree; the two that differ are errors already in the log

*Before switching*

| Month | Released by hand | Automated | Explained by |
| --- | --- | --- | --- |
| 1 to 3, 5 to 8, 10 to 12 | equal to the second decimal |  |  |
| 4 | 4.97 days | 4.42 days | an M1 error found after release |
| 9 | 4.63 days | 4.48 days | an M1 error found after release |

> **A parallel run.** The new step runs beside the old one on every month whose figure is known; each difference is explained before the old step stops.

#### [day1#wrong-automation] A plausible wrong filter agrees with none of the twelve months

*What the parallel run catches*

```python
# file: first attempt
imports = boxes[boxes.move_type != "export"]
# keeps transshipment: 0 of 12 months agree
```

- It runs, with no error, and gives figures that look right
- Only the comparison with known months shows it
- Automation moves the risk into code: the parallel run tests the code

#### [day1#switch-over] The switch-over is a decision with an owner, not a quiet change

*The decision record*

- The step, its errors and its payback
- What the parallel run compared and how many months agreed
- How long both run together, and when the manual step stops
- Who owns the code, and who signs the switch

- **Owners.** A senior analyst owns the code. The head of unit signs the switch-over after two more months of agreement.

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

### Session 3: Reproducibility as a team rule

#### [day1#s3] Reproducibility as a team rule

*Session 3*

- Rank re-run failures by the hours they cost, not by how often they occur
- Write repository rules a reviewer can check, each with its evidence
- Choose how each rule is enforced, by template, automated check or reviewer item, from its cost and what it can see

Course map: Day 1 of 3, session 3 of 4

#### [day1#rerun-rule] Each analyst knows how to keep a repository that re-runs; the unit needs a rule

*Recall DS-206 and DS-310*

- **Already learned.** DS-206: frozen inputs, a run log, relative paths, a README and a data dictionary. DS-310: re-run before you read.
- **This session.** From level 2 the reviewer re-runs every analysis (standard S-3). The re-run log shows which habits fail, and the policy follows from it.

#### [day1#quarter-of-reruns] 23 of 40 re-runs failed at least once, and the failures cost 26 hours

*Last quarter*

**38** failures logged by reviewers, each with its kind and the minutes it cost

- Every re-run is logged, as the standard asks
- The log names seven kinds of failure
- Twenty-six hours is three days of a senior reviewer, every quarter

#### [day1#hours-not-counts] The most frequent failure costs the least: rules follow the hours

*The Pareto*

| Item | Value |
| --- | --- |
| Manual step (4) | 9.8 h |
| README drift (6) | 5.1 h |
| Missing input (5) | 5.0 h |
| No lock file (7) | 2.5 h |
| Absolute path (9) | 1.3 h |
| Undefined column, no seed | 1.2, 1.1 h |

Hours lost by kind of failure, with the count of failures in brackets (Lab 1.3, task 1).

#### [day1#rule-shape] A rule names what the repository holds, and the evidence a reviewer checks

*One rule*

| Weak | Checkable | Evidence |
| --- | --- | --- |
| Keep the README up to date | The README names only files the repository holds; its numbers are written by the code | Each file and number found |
| Document your data | A data dictionary defines every column of every input and output | The dictionary file |
| Avoid manual work | Every step from source to figure is in the code | Each figure traced to its line |

#### [day1#three-mechanisms] Three ways to enforce a rule, each with its cost

*Enforcement*

- **Template repository.** Four hours once. Folders, lock file and dictionary in place; covers new repositories only.
- **Automated check.** About three hours per check, then free on every commit. Sees only what is in the files.
- **Reviewer item.** Nothing to set up, five minutes on every re-run. Catches what needs judgement.

#### [day1#what-a-script-sees] A script finds five kinds in the cargo-dwell repository; it cannot see a manual step

*The automated check*

```text
# file: repo_lint(cargo_dwell)
absolute path   dwell.py line 4
missing input   reads data/berth_lookup.csv
no seed         a random sample, no seed
no lock file    no pinned versions
README drift    names containers.csv
```

- A repository a senior analyst sent last quarter
- Every finding is in the files, so a machine can find it
- A hand edit leaves no trace in the files: only a reviewer who traces each figure finds it

#### [day1#rerun-cost] Nineteen hours of setup; about eighteen hours saved every quarter after

*The policy pays*

- Five automated checks, a template, one reviewer item
- The first quarter roughly breaks even
- The policy moves the cost from the reviewer to the analyst, where it is smallest

- **Your call as head of unit.** A repository that fails the automated check goes back to its analyst before the review starts. The review clock starts when it passes.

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

### Session 4: Rules for AI-assisted analysis

#### [day1#s4] Rules for AI-assisted analysis

*Session 4*

- Turn the national generative AI guidelines into rules for analytical work
- Specify the process evidence each analyst keeps
- Test a rule set on real cases before adopting it

Course map: Day 1 of 3, session 4 of 4

#### [day1#assisted-share] When an assistant drafts the analysis, the analyst's duty does not move

*Why rules now*

- The drafting assistant produces code, numbers and summaries in seconds
- A fluent draft looks reviewed; it is not
- The national guidelines put the duty to verify on the **user**

- **What a unit needs.** Rules an analyst can follow before the deadline and a reviewer can check from the files.

#### [day1#guideline-duties] Five duties the unit's rules must carry

*The national guidelines*

| Duty, in our words | Where |
| --- | --- |
| Check generated content for accuracy before it is used | 3.2 Reliability and Safety |
| Tell recipients when content was created with generative AI | 3.3 Transparency and Interpretability |
| Enter no data classified restricted or higher; public data only | 3.5 Privacy and Security |
| Keep a clear record of an analysis done with generative AI | Practical guidelines: analysing data |
| Verify outputs and generated code before use | Appendix 2: checklist |

#### [day1#four-rule-kinds] Verify, disclose, keep, and what data may go in

*The rule set*

- **Verify.** Re-run every assisted number in your own code before it enters a draft
- **Disclose.** A line on the deliverable: which tool, which parts, who verified
- **Keep.** Prompts, outputs and a verification record in the repository
- **Data.** Public or anonymised data only, approved tools only

#### [day1#checkable-rule] A rule a reviewer cannot check from the files is a wish

*Checkable*

| A wish | A rule |
| --- | --- |
| Use the assistant responsibly | Re-run every number it produced, in your own code, before it enters a draft |
| Be transparent about AI use | Every deliverable with assisted content carries a disclosure line: tool, parts, verifier |
| Protect sensitive data where possible | Only public or anonymised data goes to a hosted assistant |

#### [day1#eight-scenarios] Eight scenarios from the unit decide whether the rules work

*Test before adopting*

- **Allowed.** Explaining an error message; the approved tool on public statistics, prompts kept
- **Needs action.** Code checked by hand but no record kept; an analyst who never works unaided
- **Breach.** A pilot roster pasted in; no disclosure on a board paper; an unchecked 18%; an unapproved tool

#### [day1#unaided-practice] Who cannot do the work unaided cannot tell when the draft is wrong

*Keeping the skill*

- Verification needs the skill the assistant replaces
- One analysis a quarter without an assistant, reviewed like any other
- The supervised check of this course is AI-off for the same reason

> **Day 2.** The same idea returns in development plans: every plan keeps unaided practice in the work.

#### [day1#check-restricted-data] An approved assistant and a restricted file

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

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Proportionate.** The level comes from the effect of an error and the complexity, with written definitions a peer applies the same way.
- **Automate by payback.** Automate the manual steps that pay back within a year, and run them in parallel before switching. The re-run log writes the repository policy.
- **Checkable rules.** Assisted work is verified, disclosed and kept, and only public data goes to an assistant.

#### [day1#next] Day 2: Review and develop

*Next*

Tomorrow's first review is AI-off: you form your own judgement before you compare it with a colleague's. Bring your Day 1 standard and rules; the labs also supply reference versions, and the unit's checklist.
