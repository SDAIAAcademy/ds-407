<!-- academy:title -->
# Leading Analytical Work: Review, Standards and Stakeholders

قيادة العمل التحليلي: المراجعة والمعايير وأصحاب المصلحة

Data Science Track · SDAIA Academy · DS-407 · Level 400

Set the unit's quality standard, run review as a system, and hold the line on evidence with sponsors

Participants lead the analytics unit of a fictional port authority with four terminals (the case organisation): twelve analysts whose work increasingly starts as an assistant's draft. They write a proportionate quality-assurance standard, decide which manual steps to automate, turn a quarter of re-runs into repository rules, set the unit's rules for AI-assisted work and the hours to verify it, review colleagues' analyses and turn findings into feedback, agree a KPI definition with the domain teams that own it, and negotiate scope and deadline with role-played sponsors, one of whom asks for an unfavourable result to be dropped. DS-310 teaches reviewing one analysis; this course sets the standards and runs the system.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/ds-407/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Design a proportionate quality-assurance standard for analytical work, with assurance levels, sign-off rules, repository rules and a payback rule for automating manual steps, given the unit's log of 30 requests with their uses and risks, its error log and its record of re-runs | Performance | a standard with which a peer, working independently, assigns the same assurance levels to six new requests |
| LO2 | Review analyses by others, including assistant-drafted ones, rank findings by their effect on the decision and calibrate severity with a second reviewer, given three seeded-flaw analysis repositories | Performance | review notes that find the seeded critical flaws, and a severity agreement table with the second reviewer |
| LO3 | Design rules for AI-assisted analysis covering verification, disclosure and the process evidence each analyst keeps, and plan the verification capacity they need, given the national generative AI guidelines and the unit's log of assisted drafts | Performance | a one-page rule set and a verification rule whose weekly demand fits the unit's hours |
| LO4 | Prepare feedback and a development plan for an analyst from review findings, given a reviewed notebook and the analyst's skills profile | Applied | a feedback note and three-month plan that a peer judges specific |
| LO5 | Lead a negotiation with a sponsor on scope and deadline, and agree a KPI definition with the domain teams that own it, recording both, given a role-played sponsor whose constraints change during the meeting and two teams' definitions of one KPI | Performance | a scope agreement, a signed KPI definition card and an observer's rubric score |
| LO6 | Decide how to respond to pressure to change or suppress a finding, and record the reasons, given a scripted request to remove an unfavourable subgroup result | Performance | a decision record citing the unit's standard and the ethics principles |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Set the standard | Assurance proportionate to risk; Automating error-prone manual steps; Reproducibility as a team rule; Rules for AI-assisted analysis | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Review and develop | Calibrating reviewers; Verification capacity for assisted work; Feedback that builds skill; Review capacity and mentoring | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Work with sponsors | Scope and deadline; Agreed definitions and new methods; Pressure on a finding; Reporting quality and correcting errors | [`slides/day3.html`](slides/day3.html) |
| Capstone | Capstone: the staffing pack and the review meeting |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**A fictional port authority.** The port authority is the case organisation; its analytics unit of twelve analysts serves marine operations, commercial affairs, finance and staffing, with more and more work starting as a draft by the unit's drafting assistant. Participants, as the unit's head, write the assurance standard from a log of 30 requests, choose which manual step to automate from a year of errors, write repository rules from a quarter of re-runs, set rules for assisted work and the hours to verify it, calibrate severity with a second reviewer on a seeded-flaw berth-delay analysis, write feedback and a review rota, agree a KPI definition and test a queueing method new to the unit, and negotiate scope and a pressured subgroup finding with two role-played sponsors. The capstone is the quality-assurance pack for the marine pilot staffing analysis. All data is synthetic and generated with a fixed seed.

The roles: the head of the analytics unit (the participant's role); two senior analysts, the second reviewer (A01) and the analyst whose repositories are re-run (A02); a new analyst (A10); the director of marine operations and the deputy chief executive for commercial affairs, the two sponsors; the data protection officer. The case names nobody: people appear by role, analysts by code (A01 to A12) and vessel masters by code. All are invented roles in a fictional authority.

<!-- academy:labs -->
## Labs

Every lab is a notebook in `labs/`. Open it in Google Colab from the course page, or run it locally with `uv`. Exercises raise `NotImplementedError` until they are done; the reference versions are in `labs/solutions/`.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | Six requests, four levels | [`D1_1_assurance_levels.ipynb`](labs/D1_1_assurance_levels.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_1_assurance_levels.ipynb) |
| 1.2 | Day 1 · Session 2 | Which manual step to automate first | [`D1_2_automate_manual_steps.ipynb`](labs/D1_2_automate_manual_steps.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_2_automate_manual_steps.ipynb) |
| 1.3 | Day 1 · Session 3 | Rules from a quarter of re-runs | [`D1_3_repository_policy.ipynb`](labs/D1_3_repository_policy.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_3_repository_policy.ipynb) |
| 1.4 | Day 1 · Session 4 | Rules for assisted work | [`D1_4_ai_rules.ipynb`](labs/D1_4_ai_rules.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_4_ai_rules.ipynb) |
| 2.1 | Day 2 · Session 1 | Two reviewers, one analysis | [`D2_1_calibrate_reviewers.ipynb`](labs/D2_1_calibrate_reviewers.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_1_calibrate_reviewers.ipynb) |
| 2.2 | Day 2 · Session 2 | Verification hours for assisted drafts | [`D2_2_verification_capacity.ipynb`](labs/D2_2_verification_capacity.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_2_verification_capacity.ipynb) |
| 2.3 | Day 2 · Session 3 | Feedback and a three-month plan | [`D2_3_feedback_plan.ipynb`](labs/D2_3_feedback_plan.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_3_feedback_plan.ipynb) |
| 2.4 | Day 2 · Session 4 | A quarter's review rota | [`D2_4_review_capacity.ipynb`](labs/D2_4_review_capacity.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_4_review_capacity.ipynb) |
| 3.1 | Day 3 · Session 1 | A result in a week | [`D3_1_scope_deadline.ipynb`](labs/D3_1_scope_deadline.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_1_scope_deadline.ipynb) |
| 3.2 | Day 3 · Session 2 | One definition, one new method | [`D3_2_kpi_new_method.ipynb`](labs/D3_2_kpi_new_method.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_2_kpi_new_method.ipynb) |
| 3.3 | Day 3 · Session 3 | Drop the feeder result? | [`D3_3_pressure_finding.ipynb`](labs/D3_3_pressure_finding.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_3_pressure_finding.ipynb) |
| 3.4 | Day 3 · Session 4 | A quality statement and a correction | [`D3_4_quality_correction.ipynb`](labs/D3_4_quality_correction.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_4_quality_correction.ipynb) |
<!-- /academy:labs -->

## Capstone

A quality-assurance pack for one high-risk analysis (applied standard, review report, scope and definition agreement, board quality statement), submitted as a repository, followed by a fifteen-minute review meeting the participant chairs with a role-played analyst and sponsor

**Submission:** A public GitHub repository link holding the pack (the applied standard, the review report, the scope and definition agreement and the board quality statement) with its commit history; then a fifteen-minute review meeting the participant chairs with a role-played analyst and sponsor, observed against a rubric.

The brief and the practice analysis are in [`labs/capstone/`](labs/capstone/README.md). Everyone is assessed on this analysis. Its answer key is public (`labs/solutions/answer_key.md`), so the marks go to the evidence, the ranking of the findings and the defence in the meeting, not to the bare list of flaws. The capstone pack is 60% of the assessment and the chaired meeting 40%; passing is 70% overall and at least 60% on each component.

## How the course runs

Three teaching days of four 50-minute sessions: 15 to 20 minutes of concepts with a checkpoint, a 25-minute lab that produces one part of the unit's quality system, then five to ten minutes on its results. Day 1 sets the standard, Day 2 runs review and develops analysts, Day 3 works with sponsors. Day 2's first-pass review is done without AI assistance, so that each reviewer forms a judgement before comparing it. The sponsor role-plays use trained role players (the trainer or a briefed colleague) and an observer with a rubric; scripted stand-ins in the labs are for practice alone.

## Pre-work and follow-up

- **Guided pre-work, before Day 1.** Run `labs/00_setup_check.ipynb`. Read the AQuA Book's guidance on proportionate assurance and the analyst, assurer and approver roles, and skim the REFORMS checklist, both listed under Sources. Bring a note on one analysis your own unit released recently: what it was used for and how much checking it got, with no personal or restricted data. Session 1 of Day 1 starts from these notes. The practice page of the course site holds questions for each session.
- **Tracked follow-up task, after the course.** Within six weeks, apply your checklist to one real analysis in your unit with a second reviewer, and bring back the agreement table and the checklist sentence you changed. Keep personal and restricted data out of anything you share.

## Prerequisites

- DS-310 Problem Framing and Analytical Review
- DS-206 Analysis with AI Assistants: Delegate, Verify, Reproduce
- DS-307 Metrics, Semantic Models and Dashboards
- Has reviewed an analysis written by someone else and written comments the author acted on
- Uses version control for analysis code

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Notebooks and reports:** Jupyter, marimo, Quarto
- **Code and document review:** pull or merge requests on GitHub or GitLab, comments in a shared document
- **Reproducible environments:** uv with a lock file, containers
- **Assistant whose output is reviewed:** a free hosted open-weight model, the assistant the participant's unit already uses
<!-- /academy:tools -->

<!-- academy:sources -->
## Sources

### Analytical quality assurance

- [HM Government Analysis Function: The AQuA Book, guidance on producing quality analysis for government (2025 edition)](https://www.gov.uk/guidance/the-aqua-book)
- [Kapoor et al. (2024): REFORMS, consensus-based recommendations for machine-learning-based science, Science Advances](https://doi.org/10.1126/sciadv.adk3452)
- [REFORMS checklist and guidelines](https://reforms.cs.princeton.edu/)

### Reproducible pipelines and new methods

- [Government Analysis Function: Reproducible Analytical Pipelines (RAP) strategy](https://analysisfunction.civilservice.gov.uk/policy-store/reproducible-analytical-pipelines-strategy/)
- [Adan and Resing (2015): Queueing Systems, lecture notes, Eindhoven University of Technology](https://www.win.tue.nl/~iadan/queueing.pdf)

### Review and agreement

- [Cohen (1968): Weighted kappa, Psychological Bulletin 70(4)](https://doi.org/10.1037/h0026256)
- [Parasuraman and Manzey (2010): Complacency and bias in human use of automation, Human Factors 52(3)](https://doi.org/10.1177/0018720810376055)

### National references

- [SDAIA: Generative AI Guidelines for Government](https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf)
- [SDAIA: AI Ethics Principles](https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf)
- [Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Implementing Regulation of the Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [NDMO: Data Classification Policy](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf)
<!-- /academy:sources -->

### National references

- SDAIA Generative AI Guidelines for Government: <https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf>
- SDAIA AI Ethics Principles: <https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf>
- Personal Data Protection Law: <https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf>, and its Implementing Regulation: <https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf>
- NDMO Data Classification Policy: <https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf>

The official texts were opened for this course; the slides paraphrase them and name the section used. SDAIA lists all of its regulations and guidelines at <https://sdaia.gov.sa/en/SDAIA/about/Pages/RegulationsAndPolicies.aspx>.
