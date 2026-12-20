---
course: "Leading Analytical Work: Review, Standards and Stakeholders"
code: "DS-407"
version: "2027.3.0"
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

#### [day1#rank-by-payback] Which step would you automate first?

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

#### [day1#hours-not-counts] Which kind of failure cost the most hours?

*Count and cost*

| Item | Value |
| --- | --- |
| Absolute path (9) | 1.3 h |
| No lock file (7) | 2.5 h |
| README drift (6) | 5.1 h |
| Missing input (5) | 5.0 h |
| Manual step (4) | 9.8 h |
| Undefined column (4), no seed (3) | 1.2, 1.1 h |

In brackets: the count of failures.

**The rules follow the hours, not the counts.**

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

#### [day1#rerun-cost] 19 hours of setup: what does the policy save each quarter?

*Cost and saving*

- Five automated checks, a template, one reviewer item
- About 18 of the 26 hours; the first quarter roughly breaks even
- The cost moves from the reviewer to the analyst, where it is smallest

- **Your call as head of unit.** A repository that fails the automated check goes back to its analyst. The review starts when it passes.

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

#### [day1#eight-scenarios] Allowed, needs action, or a breach?

*Test before adopting*

| What the analyst did | Under the rules |
| --- | --- |
| Sent a board paper with an assisted summary and no word about it | Breach: no disclosure line |
| Used the approved tool on public statistics; prompts and outputs kept | Allowed |
| Tried a free chatbot found online on anonymised data | Breach: not an approved tool |
| Ran the assistant's code and checked three numbers by hand; kept the run only | Needs action: keep prompts and a verification record |

> **The test.** Two people apply the rules and reach one verdict.

#### [day1#unaided-practice] An analyst never works without the assistant. Is that a problem?

*One more case*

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

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Proportionate.** The level comes from effect and complexity, in definitions a peer applies the same way.
- **Automate by payback.** Automate what pays back within a year, after a parallel run. The re-run log writes the repository policy.
- **Checkable rules.** Assisted work is verified, disclosed and kept; the data rules hold for every tool.

#### [day1#next] Day 2: Review and develop

*Next*

Tomorrow starts with a review, without AI. Bring your Day 1 standard and rules.
