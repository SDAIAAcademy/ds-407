# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///

# %% [markdown]
# # Lab 1.2 · Which manual step to automate first
#
# Day 1 · Session 2 (Automating error-prone manual steps) · 25 min.
#
# The unit produces the same figures every week, month and quarter, and eight steps between a source and a figure
# are still done by hand. Last year's error log records 24 errors. You find which manual steps they came from,
# rank the steps by what they cost each year against what it costs to automate them, automate the first one, and
# run it beside the released figures before anyone switches over.
#
# **AI policy: AI-tutor.** A tutor may question your ranking; the numbers and the decision are yours.
#
# **Reference state.** `data/manual_steps.json` (the eight steps), `data/error_log.csv` (last year's errors),
# `data/dwell_monthly.csv` (the monthly cargo-dwell extract) and `data/dwell_released.csv` (the figures released by hand).
#
# **Tasks**
# - [ ] 1 · Count the errors by step (5')
# - [ ] 2 · Yearly cost and payback, then rank (7')
# - [ ] 3 · Automate one step and run it in parallel (8')
# - [ ] 4 · Write the automation decision (5')
# - [ ] ✱ Stretch · Which step comes second, and why not the one that takes the most time?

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
    while not Path("rassahil.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import pandas as pd
import rassahil as U

info = U.js("manual_steps")
HOUR_SAR = info["hour_sar"]
steps = pd.DataFrame(info["steps"])
log = U.csv("error_log")
print(steps[["id", "output", "step", "runs_per_year", "minutes_per_run"]].to_string(index=False))
print(f"\n{len(log)} errors last year, by cause:", log.cause.value_counts().to_dict())
print(f"An analyst hour is costed at {HOUR_SAR} SAR.")

# %% [markdown]
# ## 1 · Count the errors by step (5')
#
# Every error in the log has a cause. When the cause is a manual step, `step_id` says which one.
#
# ✏️ **Exercise** · Count the errors of each manual step, with zero for a step that caused none.

# %%
def errors_by_step(log: pd.DataFrame) -> pd.Series:
    # BEGIN SOLUTION
    return log[log.cause == "manual step"].groupby("step_id").size().reindex(steps.id, fill_value=0)
    # END SOLUTION


# %%
try:
    errs = errors_by_step(log)
except NotImplementedError:
    errs = pd.Series(U.reference("manual")["errors_by_step"])
errs = errs.reindex(steps.id, fill_value=0)
print(errs.to_string())
print(f"{int(errs.sum())} of {len(log)} errors ({errs.sum() / len(log):.0%}) came from a manual step")
U.check(int(errs.sum()) == int((log.cause == "manual step").sum()), "every manual-step error is counted against its step")

# %% [markdown]
# ## 2 · Yearly cost and payback, then rank (7')
#
# A manual step costs the unit twice: the time it takes every run, and the errors it lets through.
#
# - time cost a year = runs a year × minutes a run ÷ 60 × the hour rate
# - error cost a year = errors last year × the cost of one error
# - cost to automate = hours to automate × the hour rate
# - payback in months = cost to automate ÷ (time cost + error cost) × 12
#
# ✏️ **Exercise** · Add the four columns and sort the steps by payback.

# %%
def rank(steps: pd.DataFrame, errs: pd.Series) -> pd.DataFrame:
    # BEGIN SOLUTION
    t = steps.assign(errors=steps.id.map(errs).astype(int))
    t["time_sar"] = t.runs_per_year * t.minutes_per_run / 60 * HOUR_SAR
    t["error_sar"] = t.errors * t.cost_per_error_sar
    t["yearly_sar"] = t.time_sar + t.error_sar
    t["automate_sar"] = t.automate_hours * HOUR_SAR
    t["payback_months"] = (t.automate_sar / t.yearly_sar * 12).round(1)
    return t.sort_values("payback_months").reset_index(drop=True)
    # END SOLUTION


# %%
try:
    ranked = rank(steps, errs)
except NotImplementedError:
    ranked = pd.DataFrame(U.reference("manual")["ranking"]).merge(steps, on="id")
cols = ["id", "output", "errors", "time_sar", "error_sar", "yearly_sar", "automate_sar", "payback_months"]
print(ranked[cols].round(1).to_string(index=False))
U.check(ranked.iloc[0]["id"] == U.reference("manual")["ranking"][0]["id"], "the step that pays back fastest comes first")
most_time = steps.assign(h=steps.runs_per_year * steps.minutes_per_run / 60).sort_values("h", ascending=False).iloc[0]
print(f"\nBy time alone, {most_time.id} would come first ({most_time.h:.0f} hours a year).")

# %% [markdown]
# ## 3 · Automate one step and run it in parallel (8')
#
# M1 removes transshipment boxes from the monthly extract by hand, before the mean import dwell is taken. In code,
# the step is one filter. Before anyone stops the manual step, the automated one runs beside it on every month of
# last year: it must agree with each month the review confirmed, and every month where it differs must be an error
# already in the log.
#
# ✏️ **Exercise** · Compute the mean import dwell of each month from the extract, as the note defines it: import
# boxes only, rounded to two decimals.

# %%
boxes = U.csv("dwell_monthly")
released = U.released_dwell()
print(boxes.head(3).to_string(index=False))


def automated_dwell(boxes: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    return boxes[boxes.move_type == "import"].groupby("month").dwell_days.mean().round(2).to_dict()
    # END SOLUTION


# %%
try:
    auto = automated_dwell(boxes)
except NotImplementedError:
    auto = {int(k): v for k, v in U.reference("manual")["parallel"]["automated"].items()}
run = U.parallel_run(auto, released)
print(run.to_string(index=False))
differ = run[~run.agree].month.tolist()
logged = log[(log.step_id == "M1") & (log.found == "after release")].month.tolist()
print("months that differ:", differ, "| M1 errors found after release:", logged)
U.check(int(run.agree.sum()) >= 10, "the automated step agrees with at least ten released months")
U.check(sorted(differ) == sorted(logged), "every month that differs is an M1 error in the log")

# %% [markdown]
# A parallel run also catches a wrong automation. Here is the filter an analyst might write first, keeping every box
# that is not an export:

# %%
wrong = boxes[boxes.move_type != "export"].groupby("month").dwell_days.mean().round(2).to_dict()
print("a filter that keeps transshipment agrees with", int(U.parallel_run(wrong, released).agree.sum()), "of 12 months")

# %% [markdown]
# ## 4 · Write the automation decision (5')
#
# ✏️ **Exercise** · Fill the decision record: the step, the evidence for it, the yearly cost, the cost to automate,
# the payback, what the parallel run showed, when the manual step stops, and who owns the code. Then fix whatever
# `U.decision_problems` returns.

# %%
def decision(ranked: pd.DataFrame, run: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    m1 = ranked.set_index("id").loc["M1"]
    return {"step": "M1: remove transshipment boxes by hand for the monthly cargo-dwell note",
            "evidence": f"{int(m1.errors)} errors last year in the error log, 2 of them found after release",
            "yearly_cost_sar": int(m1.yearly_sar), "automate_cost_sar": int(m1.automate_sar),
            "payback_months": float(m1.payback_months),
            "parallel_run": f"{int(run.agree.sum())} of 12 months agree; months {', '.join(map(str, run[~run.agree].month))} differ, and each is an M1 error in the error log",
            "switch_over": "Run both for the next two monthly notes; switch when they agree, then stop the manual step",
            "owner": "A senior analyst owns the code; the head of unit signs the switch-over"}
    # END SOLUTION


# %%
try:
    rec = decision(ranked, run)
except NotImplementedError:
    rec = U.reference("manual")["record"]
probs = U.decision_problems(rec)
print("\n".join(probs) or "no problems")
U.check(not probs, "the decision record is complete")
U.save("automation_decision.md", "# Automation decision: the first manual step\n\n" +
       "\n".join(f"- **{k.replace('_', ' ')}**: {v}" for k, v in rec.items()) + "\n")

# %% [markdown]
# ## ✱ Stretch · The second step
#
# M3 and M7 also pay back within two months; M8 and M6 do not pay back within a year. M2 takes the most time of
# all. Write two sentences: which step you would automate second, and why not M2.

# %%
print(ranked[["id", "step", "time_sar", "error_sar", "payback_months"]].round(1).to_string(index=False))

# %% [markdown]
# ## Checkpoint
#
# 1. M2 takes the most hours a year. Why is it not first?
#    <details><summary>Answer</summary>Its errors are cheap, so it pays back in about three months. M1's errors reached
#    released figures, and it pays back in about one month.</details>
# 2. What does the parallel run prove, and what does it not prove?
#    <details><summary>Answer</summary>It proves the code reproduces every month the review confirmed and explains the
#    rest. It does not prove the definition is right: it reproduces the definition the unit already used.</details>
# 3. A third month differs, and it is not in the error log. What do you do?
#    <details><summary>Answer</summary>Hold the switch. Either the code or the released figure is wrong, and you find
#    out which first; a released figure found wrong gets a correction notice (standard S-10).</details>
#
# **Carry forward.** `out/automation_decision.md`. Lab 1.3 starts from `data/rerun_record.csv`.
