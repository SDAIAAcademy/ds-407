---
course: "Leading Analytical Work: Review, Standards and Stakeholders"
code: "DS-407"
version: "2027.5.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-407/slides/day2.html"
---

# Leading Analytical Work: Review, Standards and Stakeholders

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
