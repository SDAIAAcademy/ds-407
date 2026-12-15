---
course: "Leading Analytical Work: Review, Standards and Stakeholders"
code: "DS-407"
version: "2027.2.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-407/index.html"
---

# Leading Analytical Work: Review, Standards and Stakeholders

قيادة العمل التحليلي: المراجعة والمعايير وأصحاب المصلحة

Data Science Track · 3 teaching days + capstone day · 21 hours · Level 400

Set the unit's quality standard, run review as a system, and hold the line on evidence with sponsors

Participants lead the analytics unit of a fictional port authority with four terminals (the case organisation): twelve analysts whose work increasingly starts as an assistant's draft. They write a proportionate quality-assurance standard, decide which manual steps to automate, turn a quarter of re-runs into repository rules, set the unit's rules for AI-assisted work and the hours to verify it, review colleagues' analyses and turn findings into feedback, agree a KPI definition with the domain teams that own it, and negotiate scope and deadline with role-played sponsors, one of whom asks for an unfavourable result to be dropped. DS-310 teaches reviewing one analysis; this course sets the standards and runs the system.

**Who it is for:** Specialists. Data scientists who have completed the level 300 core and practicum, or can show equivalent work: an analysis they led from question to recommendation and defended.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**A fictional port authority.** The port authority is the case organisation; its analytics unit of twelve analysts serves marine operations, commercial affairs, finance and staffing, with more and more work starting as a draft by the unit's drafting assistant. Participants, as the unit's head, write the assurance standard from a log of 30 requests, choose which manual step to automate from a year of errors, write repository rules from a quarter of re-runs, set rules for assisted work and the hours to verify it, calibrate severity with a second reviewer on a seeded-flaw berth-delay analysis, write feedback and a review rota, agree a KPI definition and test a queueing method new to the unit, and negotiate scope and a pressured subgroup finding with two role-played sponsors. The capstone is the quality-assurance pack for the marine pilot staffing analysis. All data is synthetic and generated with a fixed seed.

## The course

### Day 1: Set the standard

Slides: https://sdaiaacademy.github.io/ds-407/slides/day1.md

- **Session 1: Assurance proportionate to risk**
  - Explain the four assurance roles and why the assurer is independent of the analyst
  - Grade a request by the effect of an error and the complexity of the work
  - Assign an assurance level with a matrix a peer applies the same way
  - [Lab 1.1: Six requests, four levels (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_1_assurance_levels.ipynb)
- **Session 2: Automating error-prone manual steps**
  - Trace the errors in recurring outputs to the manual steps that let them in
  - Rank manual steps by the yearly cost of their time and errors against the cost to automate
  - Prove an automated step with a parallel run on months whose figures are known
  - [Lab 1.2: Which manual step to automate first (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_2_automate_manual_steps.ipynb)
- **Session 3: Reproducibility as a team rule**
  - Rank re-run failures by the hours they cost, not by how often they occur
  - Write repository rules a reviewer can check, each with its evidence
  - Choose how each rule is enforced, by template, automated check or reviewer item, from its cost and what it can see
  - [Lab 1.3: Rules from a quarter of re-runs (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_3_repository_policy.ipynb)
- **Session 4: Rules for AI-assisted analysis**
  - Turn the national generative AI guidelines into rules for analytical work
  - Specify the process evidence each analyst keeps
  - Test a rule set on real cases before adopting it
  - [Lab 1.4: Rules for assisted work (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D1_4_ai_rules.ipynb)

### Day 2: Review and develop

Slides: https://sdaiaacademy.github.io/ds-407/slides/day2.md

- **Session 1: Calibrating reviewers**
  - Rate review findings by their effect on the decision
  - Measure agreement between two reviewers, beyond chance
  - Turn disagreements into clearer checklist wording
  - [Lab 2.1: Two reviewers, one analysis (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_1_calibrate_reviewers.ipynb)
- **Session 2: Verification capacity for assisted work**
  - Compare weekly verification demand, by output type and level, with the hours budgeted
  - Recognise rubber-stamping in verification records
  - Set a verification rule, with a cap and a monitor, whose demand fits capacity
  - [Lab 2.2: Verification hours for assisted drafts (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_2_verification_capacity.ipynb)
- **Session 3: Feedback that builds skill**
  - Choose the findings worth raising with an analyst
  - Write feedback that names the reasoning, not only the error
  - Plan development with goals, evidence and unaided practice
  - [Lab 2.3: Feedback and a three-month plan (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_3_feedback_plan.ipynb)
- **Session 4: Review capacity and mentoring**
  - Estimate a quarter's review hours from assurance levels
  - Assign reviewers under separation and seniority rules
  - Use review pairings to develop analysts
  - [Lab 2.4: A quarter's review rota (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D2_4_review_capacity.ipynb)

### Day 3: Work with sponsors

Slides: https://sdaiaacademy.github.io/ds-407/slides/day3.md

- **Session 1: Scope and deadline**
  - Size questions against a deadline, review time included
  - Offer options when a request cannot be met as asked
  - Record what was agreed and what was not
  - [Lab 3.1: A result in a week (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_1_scope_deadline.ipynb)
- **Session 2: Agreed definitions and new methods**
  - Explain why two teams' figures for one KPI differ, from their definitions
  - Agree a KPI definition owned and signed by the domain team, with change control
  - Test a new method on a known answer and plan an expert review before its first result is used
  - [Lab 3.2: One definition, one new method (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_2_kpi_new_method.ipynb)
- **Session 3: Pressure on a finding**
  - Tell a legitimate challenge from pressure to suppress
  - Respond with options that keep the finding
  - Record a decision with its reasons and references
  - [Lab 3.3: Drop the feeder result? (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_3_pressure_finding.ipynb)
- **Session 4: Reporting quality and correcting errors**
  - Write a quality statement a board can read
  - Correct a released figure quickly and openly
  - Link a correction to the change in process
  - [Lab 3.4: A quality statement and a correction (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-407/blob/main/labs/D3_4_quality_correction.ipynb)

### Capstone: Capstone: the staffing pack and the review meeting

Slides: https://sdaiaacademy.github.io/ds-407/slides/capstone.md

## Capstone

A quality-assurance pack for one high-risk analysis (applied standard, review report, scope and definition agreement, board quality statement), submitted as a repository, followed by a fifteen-minute review meeting the participant chairs with a role-played analyst and sponsor

**What you submit:** A public GitHub repository link holding the pack (the applied standard, the review report, the scope and definition agreement and the board quality statement) with its commit history; then a fifteen-minute review meeting the participant chairs with a role-played analyst and sponsor, observed against a rubric.

**Rubric:**

- Standard: 20%
- Review findings: 30%
- Scope and definition agreement: 20%
- Quality statement: 20%
- Clarity: 10%

## Outcomes

- **LO1** Design a proportionate quality-assurance standard for analytical work, with assurance levels, sign-off rules, repository rules and a payback rule for automating manual steps, given the unit's log of 30 requests with their uses and risks, its error log and its record of re-runs (Performance) Evidence: a standard with which a peer, working independently, assigns the same assurance levels to six new requests
- **LO2** Review analyses by others, including assistant-drafted ones, rank findings by their effect on the decision and calibrate severity with a second reviewer, given three seeded-flaw analysis repositories (Performance) Evidence: review notes that find the seeded critical flaws, and a severity agreement table with the second reviewer
- **LO3** Design rules for AI-assisted analysis covering verification, disclosure and the process evidence each analyst keeps, and plan the verification capacity they need, given the national generative AI guidelines and the unit's log of assisted drafts (Performance) Evidence: a one-page rule set and a verification rule whose weekly demand fits the unit's hours
- **LO4** Prepare feedback and a development plan for an analyst from review findings, given a reviewed notebook and the analyst's skills profile (Applied) Evidence: a feedback note and three-month plan that a peer judges specific
- **LO5** Lead a negotiation with a sponsor on scope and deadline, and agree a KPI definition with the domain teams that own it, recording both, given a role-played sponsor whose constraints change during the meeting and two teams' definitions of one KPI (Performance) Evidence: a scope agreement, a signed KPI definition card and an observer's rubric score
- **LO6** Decide how to respond to pressure to change or suppress a finding, and record the reasons, given a scripted request to remove an unfavourable subgroup result (Performance) Evidence: a decision record citing the unit's standard and the ethics principles

## Tools

- **Notebooks and reports:** Jupyter, marimo, Quarto
- **Code and document review:** pull or merge requests on GitHub or GitLab, comments in a shared document
- **Reproducible environments:** uv with a lock file, containers
- **Assistant whose output is reviewed:** a free hosted open-weight model, the assistant the participant's unit already uses

## Prerequisites

- DS-310 Problem Framing and Analytical Review
- DS-206 Analysis with AI Assistants: Delegate, Verify, Reproduce
- DS-307 Metrics, Semantic Models and Dashboards
- Has reviewed an analysis written by someone else and written comments the author acted on
- Uses version control for analysis code
- Setup: a laptop processor with uv, or Google Colab. Nothing downloads a model; a free hosted model key is optional (every assistant and tutor cell has a stand-in). Run 00_setup_check before Day 1; see labs/README.md.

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

---

SDAIA Academy · Data Science Track · Leading Analytical Work: Review, Standards and Stakeholders

Course version 2027.2.0 · engine 1.0.4 · built 2026-12-15 · commit b7e8983
