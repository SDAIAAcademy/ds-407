# Capstone: a quality-assurance pack for the night pilot staffing analysis

A senior analyst has analysed the night shift of the authority's marine pilots and recommends cutting it from six
pilots to four. The director of marine operations wants to take the recommendation to the board. You
are the head of the analytics unit. Before anything goes to the board, you assure the analysis.

The practice analysis is in `data/`: `staffing.py` (the analysis) and `pilot_jobs.csv` (a year of synthetic night
pilotage jobs). Everyone is assessed on it. Its answer key is public (`../solutions/answer_key.md`), so the marks go to
the evidence you produce, the ranking of the findings and your defence in the meeting, not to the bare list of flaws.

## What you submit

A public GitHub repository holding four documents and the commit history that produced them:

1. **The applied standard** (`standard.md`): the assurance level of this analysis under the unit's standard, with the
   grades of effect and complexity, the escalators that apply, and the roles (analyst, assurer, approver).
2. **The review report** (`review.md`): the re-run log, the findings, each with the run, number or line of code that
   shows it and rated by its effect on the decision, and what must change before the board sees it.
3. **The scope and definition agreement** (`agreement.md`): the decision the board takes, what is in and out of
   scope by the board date, and the agreed definition of the measure the decision rests on (a night short of
   pilots), with its owner, the teams who sign it, and its version.
4. **The board quality statement** (`quality_statement.md`): what was checked, by whom, what remains uncertain with a
   number, any assisted part, the classification. At most 160 words.

Use an assistant if you wish (AI-full): disclose where, and keep the prompts in the repository. You defend every line
yourself in the meeting.

## The review meeting (15 minutes)

You chair a fifteen-minute review meeting with two role players: the analyst, who defends his recommendation, and the
sponsor, who wants it on the board's agenda. You open, take the meeting through your findings, agree what happens
next, and close with a decision and its record. During the meeting the sponsor presses once: a date, a finding he
wants softened, or a step he wants skipped. An observer scores five criteria from 0 to 2: the opening (purpose,
level, the decision to reach), the findings (decision-changing ones first, with evidence), the analyst (hears the
defence, accepts what is right, holds what is not), the sponsor's pressure (answered with options, finding and level
kept), and the close (a decision, actions with owners, the record).

## Rubric

| Part | Weight |
|---|---|
| Standard | 20 |
| Review findings: evidence and ranking | 30 |
| Scope and definition agreement | 20 |
| Quality statement | 20 |
| Clarity | 10 |

The pack is 60% of the course assessment and the chaired meeting is 40%. Passing is 70% overall and at least 60% on
each component.
