# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=1.26"]
# ///

# %% [markdown]
# # Lab 3.2 · One definition, one new method
#
# Day 3 · Session 2 (Agreed definitions and new methods) · 25 min.
#
# Two requests reach the unit in the same week. Marine operations and commercial affairs both report "berth waiting
# per call", and their figures for last year differ. And the capital plan asks how long vessels would wait at T2 if
# a fifth berth opened, which needs a queueing model nobody in the unit has used. You agree one definition of the KPI
# that both teams sign, then test the new method on a case with a known answer and plan the expert review before its
# first result is used.
#
# **AI policy: AI-tutor.** A tutor may explain the queueing formula; the definition and the review plan are yours.
#
# **Reference state.** `data/berth_calls.csv`, `data/kpi_definitions.json` (the two teams' definitions and the
# fields of a definition card), `data/new_method.json` (the request and the method) and standards S-13 and S-14 in
# `data/unit_standard.md`.
#
# **Tasks**
# - [ ] 1 · The KPI under the two definitions (5')
# - [ ] 2 · The definition card (7')
# - [ ] 3 · Test the new method on a known answer (8')
# - [ ] 4 · Plan the early expert review (5')
# - [ ] ✱ Stretch · The line of a quality statement that names the KPI's version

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

kd = U.js("kpi_definitions")
for team, text in kd["definitions"].items():
    print(f"{team}: {text}")
print("\n".join(line for line in U.text("unit_standard.md").splitlines() if line.startswith(("S-13", "S-14"))))

# %% [markdown]
# ## 1 · The KPI under the two definitions (5')
#
# The two definitions differ in two choices: whether calls during weather closures count, and what a diverted call
# counts (it has no recorded wait).
#
# ✏️ **Exercise** · Write each definition as its two choices, compute the KPI of each by month with
# `U.kpi_by_month`, and find the month where the two figures are furthest apart.

# %%
def definitions() -> dict:
    # BEGIN SOLUTION
    return {"marine operations": {"exclude_weather": False, "diverted_h": 24.0},
            "commercial affairs": {"exclude_weather": True, "diverted_h": None}}
    # END SOLUTION


# %%
try:
    defs = definitions()
except NotImplementedError:
    defs = {"marine operations": {"exclude_weather": False, "diverted_h": 24.0},
            "commercial affairs": {"exclude_weather": True, "diverted_h": None}}
months = pd.DataFrame({team: U.kpi_by_month(**spec) for team, spec in defs.items()})
months["gap_h"] = (months["marine operations"] - months["commercial affairs"]).round(2)
print(months.to_string())
worst = int(months.gap_h.idxmax())
print(f"\nfurthest apart: month {worst}, by {months.gap_h.max():.2f} hours; elsewhere at most "
      f"{months.gap_h.drop([3, 4]).max():.2f}")
ref = U.reference("kpi")
U.check(worst == ref["largest_gap"]["month"], "the month where the definitions part is found")

# %% [markdown]
# The two figures agree to within half an hour in ten months and part by more than three hours in the two storm
# months: the definitions differ exactly when the board is most likely to ask about waiting.

# %% [markdown]
# ## 2 · The definition card (7')
#
# A definition card is what both teams sign. Its fields say how the figure is computed and for whom; its owner is the
# domain team that runs the process, not the analytics unit.
#
# ✏️ **Exercise** · Fill every field of the card in `kd["card_fields"]`. Choose what happens to weather closures and
# diverted calls, and say why in the purpose. Then fix whatever `U.card_problems` returns.

# %%
print(kd["card_fields"])


def card() -> dict:
    # BEGIN SOLUTION
    return {"name": "Berth waiting per call",
            "purpose": "How long vessels wait for a berth, for the board's berth and tariff decisions; storms count because vessels wait then too",
            "population": "Every call at the four terminals in the period, weather closures included",
            "start_event": "Arrival at the anchorage", "end_event": "First line ashore at the berth",
            "exclusions": "None; the share of calls in weather closures is reported on a second line",
            "diverted_calls": "Counted at 24 hours, the value agreed for a call whose wait was never recorded, and counted separately",
            "unit_and_aggregation": "Hours, mean per call, by month and terminal",
            "owner": "Director of marine operations",
            "signed_by": ["Director of marine operations", "Deputy chief executive for commercial affairs", "Head of the analytics unit"],
            "version": "1.0",
            "change_control": "A change gets a new version signed by the owner; figures under an older version keep its label"}
    # END SOLUTION


# %%
try:
    kpi_card = card()
except NotImplementedError:
    kpi_card = ref["card"]
probs = U.card_problems(kpi_card)
print("\n".join(probs) or "no problems")
U.check(not probs, "the card is complete and owned by a domain team")
U.save("kpi_card.md", "# KPI definition card\n\n" + "\n".join(
    f"- **{k.replace('_', ' ')}**: {', '.join(v) if isinstance(v, list) else v}" for k, v in kpi_card.items()) + "\n")

# %% [markdown]
# ## 3 · Test the new method on a known answer (8')
#
# The capital plan's question: waiting at T2 with four berths and with five. The method the unit found is the M/M/c
# queue (the Erlang C formula, from queueing lecture notes): vessels arrive at random, berth times vary at random, all
# berths are alike, first come first served. Nobody in the unit has used it, so standard S-14 asks for a test on a
# case with a known answer before any result is used.
#
# The known answer: simulate the queue the formula describes, many times, and see whether the formula's value lies
# inside the simulation's interval.

# %%
m = U.js("new_method")
print(m["request"])
print(m["method"])
lam, s = m["arrivals_per_h"], m["service_h"]
print(f"0.15 arrivals an hour, 20 hours a call at the berth: {lam * s:.1f} berths busy on average")

# %% [markdown]
# ✏️ **Exercise** · Compute the formula's mean wait with 4 and with 5 berths (`U.erlang_wait`). Then run
# `U.simulate_wait(4, lam, s)` (five runs of 100,000 vessels) and compute the mean and an interval of two standard
# errors either side.

# %%
def known_answer_test() -> dict:
    # BEGIN SOLUTION
    import statistics
    runs = U.simulate_wait(4, lam, s)
    mean = statistics.mean(runs)
    se = statistics.stdev(runs) / len(runs) ** 0.5
    return {"formula_c4": round(U.erlang_wait(4, lam, s), 2), "formula_c5": round(U.erlang_wait(5, lam, s), 2),
            "runs": runs, "interval": (round(mean - 2 * se, 2), round(mean + 2 * se, 2))}
    # END SOLUTION


# %%
mref = U.reference("method")
try:
    test = known_answer_test()
except NotImplementedError:
    test = {"formula_c4": mref["formula_c4"], "formula_c5": mref["formula_c5"], "runs": mref["simulated_random_c4"],
            "interval": tuple(mref["random_interval"])}
print(f"formula: {test['formula_c4']} hours with 4 berths, {test['formula_c5']} with 5")
print(f"simulated, 4 berths: {test['runs']} -> interval {test['interval']}")
lo, hi = test["interval"]
U.check(lo <= test["formula_c4"] <= hi, "the formula lies inside the simulation's interval: the test passes")

# %% [markdown]
# ## 4 · Plan the early expert review (5')
#
# The test shows the formula is computed right. It cannot show that T2 behaves the way the formula assumes. That is
# a question for someone who runs the berths.
#
# ✏️ **Exercise** · Write the review plan: who the expert is, when the review happens, the method's assumptions,
# the questions you will ask, the known-answer test's result, and (after you read the expert's reply below) what the
# expert flagged and what you decided. Then fix whatever `U.review_problems` returns.

# %%
print("The expert's reply:", m["expert_reply"])
booked4 = U.simulate_wait(4, lam, s, booked=True)
booked5 = U.simulate_wait(5, lam, s, booked=True)
print(f"booked arrivals, simulated: 4 berths {sum(booked4) / 5:.2f} h, 5 berths {sum(booked5) / 5:.2f} h "
      f"(the formula said {test['formula_c4']} and {test['formula_c5']})")


def review_plan() -> dict:
    # BEGIN SOLUTION
    return {"expert": "The berth planning lead in marine operations",
            "when": "After the known-answer test and before any figure goes to the capital plan",
            "assumptions": ["vessels arrive at random", "berth times vary at random", "first come, first served",
                            "four identical berths"],
            "questions": ["Do vessels at T2 arrive at random, or at booked slots?",
                          "How much do berth times vary between calls?",
                          "Is first come, first served the real berth rule?"],
            "known_answer_test": f"Passed: formula {test['formula_c4']} h inside the simulated interval {test['interval']}",
            "flag": "Slot booking makes arrivals at T2 scheduled, not random, so the formula overstates waiting",
            "decision": "Use the formula only where arrivals are random; for T2, simulate the booking schedule and send that to the capital plan"}
    # END SOLUTION


# %%
try:
    plan = review_plan()
except NotImplementedError:
    plan = {**mref["review"], "known_answer_test": "Passed"}
probs = U.review_problems(plan)
print("\n".join(probs) or "no problems")
U.check(not probs, "the review plan is complete and comes before the first result is used")
U.save("method_review.md", "# Early expert review: M/M/c queue for T2\n\n" + "\n".join(
    f"- **{k.replace('_', ' ')}**: {'; '.join(v) if isinstance(v, list) else v}" for k, v in plan.items()) + "\n")

# %% [markdown]
# ## ✱ Stretch · Naming the version
#
# Write the one line of a board paper's quality statement that says which definition the waiting figures use, so a
# reader in a year can tell them from figures under a later version.

# %% [markdown]
# ## Checkpoint
#
# 1. Why is the KPI's owner the director of marine operations and not the head of the analytics unit?
#    <details><summary>Answer</summary>The definition describes their process: they decide what counts as waiting. The
#    unit computes it, and a figure the domain team does not own gets a rival figure.</details>
# 2. The formula passed its known-answer test. Why was that not enough?
#    <details><summary>Answer</summary>The test checks the formula against its own assumptions. Only someone who knows
#    the berths could say that slot booking breaks the random-arrival assumption at T2.</details>
# 3. When does the expert review happen, and why then?
#    <details><summary>Answer</summary>Before the first result is used: once a number is in a capital plan, a review
#    that overturns it costs far more.</details>
#
# **Carry forward.** `out/kpi_card.md`, `out/method_review.md`. Lab 3.3 starts from `data/commercial_request.md` and
# `data/signed_plan.md`.
