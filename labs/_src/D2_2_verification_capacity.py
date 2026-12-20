# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///

# %% [markdown]
# # Lab 2.2 · Verification hours for assisted drafts
#
# Day 2 · Session 2 (Verification capacity for assisted work) · 25 min.
#
# The unit's drafting assistant drafts dashboard refreshes, ad-hoc counts, briefing notes, board figures
# and model code. The unit's rules say every assisted number is verified before it leaves the unit, and the unit
# budgets 16 hours a week for that. In week 5 the assistant was opened to every analyst. You find whether
# verification still fits the hours, look for checks that became rubber stamps, and write a rule whose demand fits.
#
# **AI policy: AI-off.** You are judging how the unit uses its assistant: form your own judgement first.
#
# **Reference state.** `data/assisted_drafts.csv` (eight weeks of drafts: type, level, minutes spent verifying,
# findings), `data/verification.json` (the minutes a full verification of each type needs, and the weekly hours) and
# standard S-12 in `data/unit_standard.md`.
#
# **Tasks**
# - [ ] 1 · Demand against capacity, week by week (6')
# - [ ] 2 · Signs of rubber-stamping (6')
# - [ ] 3 · A rule whose demand fits (8')
# - [ ] 4 · Write the rule and its monitor (5')
# - [ ] ✱ Stretch · The backlog if nothing changes

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-407.git"
    if not Path("/content/ds-407").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-407"], check=True)
    os.chdir("/content/ds-407/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("ports.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import pandas as pd
import ports as U

d = U.drafts()
v = U.js("verification")
CAP = v["capacity_hours_per_week"]
print(d.head(5).to_string(index=False))
print("\ndrafts a week:", d.groupby("week").size().to_dict())
print("minutes a full verification needs:", v["minutes_needed"])
print([line for line in U.text("unit_standard.md").splitlines() if line.startswith("S-12")][0])

# %% [markdown]
# ## 1 · Demand against capacity, week by week (6')
#
# Demand is what a full verification of every draft would take, whatever was actually spent.
#
# ✏️ **Exercise** · Compute the hours of verification each week needs, and the backlog: the hours left over at the
# end of each week, carried into the next.

# %%
def demand(d: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    t = (d.groupby("week").need_min.sum() / 60).round(1).rename("demand_h").to_frame()
    left, backlog = 0.0, []
    for h in t.demand_h:
        left = max(0.0, left + h - CAP)
        backlog.append(round(left, 1))
    t["backlog_h"] = backlog
    return t.reset_index()
    # END SOLUTION


# %%
try:
    dem = demand(d)
except NotImplementedError:
    ref = U.reference("drafts")
    dem = pd.DataFrame({"week": [int(w) for w in ref["demand_h"]], "demand_h": list(ref["demand_h"].values()),
                        "backlog_h": list(ref["backlog_h"].values())})
dem["capacity_h"] = CAP
print(dem.to_string(index=False))
over = dem[dem.demand_h > CAP].week.tolist()
print("weeks over capacity:", over)
U.check(over == U.reference("drafts")["weeks_over"], "the weeks over capacity are found")

# %% [markdown]
# ## 2 · Signs of rubber-stamping (6')
#
# When checks are short of time, people trust the draft. A verification that took less than 40% of the minutes it
# needs, and found nothing, is a sign of it.
#
# ✏️ **Exercise** · Find those drafts. Count them by week and by analyst, and compare the share of drafts with a
# finding in full checks (at least 80% of the minutes needed) and in short ones.

# %%
def rubber_stamps(d: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    return d[(d.verify_min < v["rushed_below_share"] * d.need_min) & (d.findings == 0)]
    # END SOLUTION


# %%
try:
    short = rubber_stamps(d)
except NotImplementedError:
    short = d[(d.verify_min < v["rushed_below_share"] * d.need_min) & (d.findings == 0)]
full = d[d.verify_min >= 0.8 * d.need_min]
print("short checks with no finding, by week:", short.groupby("week").size().to_dict())
print("by analyst:", short.analyst.value_counts().head(4).to_dict())
print("by level:", short.level.value_counts().sort_index().to_dict())
print(f"drafts with a finding: full checks {(full.findings > 0).mean():.0%}, short checks {(short.findings > 0).mean():.0%}")
U.check(len(short) == U.reference("drafts")["rushed"]["n"], "the short checks are found")
U.check(short.week.min() > 4, "they start only after demand passed capacity")

# %% [markdown]
# ## 3 · A rule whose demand fits (8')
#
# A rule says what is verified in full, and what is not. Standard S-12 sets the floor: every draft at level 2 or
# above is verified in full. At level 1 you may verify one draft in k in full and give the others a quick check of a
# few minutes. You may also cap the model-code drafts a week; the rest wait for the next week.
#
# ✏️ **Exercise** · Choose `sample_every`, `quick_check_min` and `cap_model_code` so that no week needs more than
# the capacity. `U.rule_hours` computes the hours each week's own drafts need under your rule;
# it leaves out the drafts that wait over the cap.

# %%
def choose_rule() -> dict:
    # BEGIN SOLUTION
    return {"sample_every": 4, "quick_check_min": 2, "cap_model_code": 2}
    # END SOLUTION


# %%
try:
    rule = choose_rule()
except NotImplementedError:
    rule = U.reference("drafts")["rule"]
hours = U.rule_hours(d, **rule)
print(pd.DataFrame({"week": hours.index, "demand_h": dem.demand_h.values, "rule_h": hours.values}).to_string(index=False))
print("without the cap:", U.rule_hours(d, rule["sample_every"], rule["quick_check_min"]).to_dict())
U.check(hours.max() <= CAP, f"each week's own drafts, up to the cap, fit in {CAP} hours")
U.check(rule["sample_every"] <= 10, "level 1 drafts are still sampled, at least one in ten")

# %% [markdown]
# ## 4 · Write the rule and its monitor (5')
#
# ✏️ **Exercise** · Write the rule for the unit: what it covers, level 2 and above, level 1, the cap, what happens in a
# week over capacity, the monitor that warns of rubber-stamping, and who owns it. Then fix whatever
# `U.vrule_problems` returns.

# %%
def write_rule(rule: dict) -> dict:
    # BEGIN SOLUTION
    return {"scope": "Every draft by the drafting assistant that leaves the analyst: dashboards, counts, notes, board figures, code",
            "level_2_up": "Verified in full before release: each number re-run, each line of code read and run",
            "level_1": f"One draft in {rule['sample_every']}, chosen at random, verified in full; the others get a {rule['quick_check_min']}-minute check of the headline number",
            "cap": f"At most {rule['cap_model_code']} model-code drafts a week; the rest wait for the next week",
            "when_over_capacity": "Drafts wait in the queue in order of level; none is released unchecked",
            "monitor": "Weekly: if more than 10% of checks take under 40% of the minutes needed and find nothing, the head of unit reviews that analyst's last five drafts",
            "owner": "The head of the analytics unit; reviewed after one quarter"}
    # END SOLUTION


# %%
try:
    written = write_rule(rule)
except NotImplementedError:
    written = {"scope": "Every draft by the drafting assistant that leaves the analyst",
               "level_2_up": "Verified in full before release",
               "level_1": "One draft in 4, chosen at random, verified in full; the others get a 2-minute check",
               "cap": "At most 2 model-code drafts a week; the rest wait", "when_over_capacity": "Drafts wait; none is released unchecked",
               "monitor": "Weekly: more than 10% short checks with no finding triggers a review", "owner": "The head of the analytics unit"}
probs = U.vrule_problems(written)
print("\n".join(probs) or "no problems")
U.check(not probs, "the rule is complete")
U.save("verification_rule.md", "# Verification of assisted drafts\n\n" +
       "\n".join(f"- **{k.replace('_', ' ')}**: {val}" for k, val in written.items()) +
       f"\n\nUnder the rule, each week's own drafts need at most {hours.max():.1f} hours, against {CAP}. Drafts that wait over the cap are not counted.\n")

# %% [markdown]
# ## ✱ Stretch · The backlog if nothing changes
#
# Keep the last four weeks' demand for another eight weeks with 16 hours a week. How many hours of unverified drafts
# would wait at the end, and what would the analysts do with them?

# %%
recent = dem.demand_h.tail(4).mean()
print(f"mean demand of the last four weeks: {recent:.1f} hours; backlog now {dem.backlog_h.iloc[-1]} hours")

# %% [markdown]
# ## Checkpoint
#
# 1. A board figure was "verified" in twelve minutes with no finding. Why is that a warning sign?
#    <details><summary>Answer</summary>A full check of a board figure needs about an hour, and full checks find
#    something in about one draft in five. A short check that finds nothing is trust in the draft, not a check.</details>
# 2. Why sample level 1 drafts instead of verifying all of them?
#    <details><summary>Answer</summary>Their errors cost little and a random sample still finds a pattern of errors. The
#    hours saved go to the drafts whose errors reach a decision.</details>
# 3. Why do drafts wait in a week over capacity, instead of getting a lighter check?
#    <details><summary>Answer</summary>A lighter check under pressure is the rubber stamp the monitor looks for. A
#    visible queue tells the head of unit that capacity, not care, is short.</details>
#
# **Carry forward.** `out/verification_rule.md`. Lab 2.3 starts from `data/new_analyst_review.json`.
