# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///

# %% [markdown]
# # Lab 1.3 · Rules from a quarter of re-runs
#
# Day 1 · Session 3 (Reproducibility as a team rule) · 25 min.
#
# Last quarter the unit's reviewers re-ran 40 analyses from their repositories before reading them, as standard S-3
# asks, and logged every failure with its kind and the minutes it cost. Each analyst already knows how to keep a
# reproducible repository. The log shows that knowing is not enough. You turn the log into the unit's repository
# policy: a rule for each costly kind of failure, the evidence a reviewer checks, how each rule is enforced, and the
# hours the policy saves.
#
# **AI policy: AI-tutor.** A tutor may question your rules; the choices are yours.
#
# **Reference state.** `data/rerun_record.csv` (one row per failure, and one row per clean re-run),
# `data/enforcement.json` (three ways to enforce a rule, with their costs) and `data/repos/cargo_dwell/` (a
# repository a senior analyst sent last quarter).
#
# **Tasks**
# - [ ] 1 · Hours lost by kind (5')
# - [ ] 2 · A rule for each costly kind, with its evidence (8')
# - [ ] 3 · How each rule is enforced, and the automated check (7')
# - [ ] 4 · Hours saved, and the policy (5')
# - [ ] ✱ Stretch · Which rule would you drop if the analysts said the policy is too long?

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

rec = U.csv("rerun_record")
enf = U.js("enforcement")
fails = rec[rec.kind != "none"]
print(f"{rec.rerun_id.nunique()} re-runs; {fails.rerun_id.nunique()} had at least one failure; {len(fails)} failures in all")
print(rec.head(6).to_string(index=False))

# %% [markdown]
# ## 1 · Hours lost by kind (5')
#
# ✏️ **Exercise** · Count the failures of each kind and the hours they cost, sort by hours, and add the cumulative
# share of hours. The kinds that make the first 80% of the hours get a rule first.

# %%
def pareto(fails: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    t = fails.groupby("kind").agg(failures=("kind", "size"), hours=("minutes_lost", "sum"))
    t["hours"] = (t.hours / 60).round(1)
    t = t.sort_values("hours", ascending=False)
    t["cum_share"] = (t.hours.cumsum() / t.hours.sum()).round(2)
    return t.reset_index()
    # END SOLUTION


# %%
try:
    par = pareto(fails)
except NotImplementedError:
    ref = U.reference("reruns")
    par = pd.DataFrame({"kind": list(ref["hours_lost"]), "hours": list(ref["hours_lost"].values())})
    par["failures"] = par.kind.map(fails.kind.value_counts())
    par["cum_share"] = (par.hours.cumsum() / par.hours.sum()).round(2)
print(par.to_string(index=False))
top = par.kind[par.cum_share.shift(fill_value=0) < 0.8].tolist()
print("\nkinds in the first 80% of hours:", top)
print("most frequent kind:", fails.kind.value_counts().idxmax())
U.check(top == U.reference("reruns")["top_80"], "the costly kinds are found by hours, not by count")

# %% [markdown]
# ## 2 · A rule for each costly kind, with its evidence (8')
#
# A rule a reviewer can check names what the repository must hold. "Keep the repository tidy" is not a rule;
# "every input is in the repository, or listed with its owner and checksum" is. The evidence is what the reviewer
# looks at to see the rule was followed.
#
# ✏️ **Exercise** · Write one rule for each kind in the log, most costly first, with its evidence.

# %%
def write_rules(kinds: list[str]) -> list[dict]:
    # BEGIN SOLUTION
    text = {
        "manual step": ("Every step from source to figure is in the code", "each reported figure traced to the line of code that makes it"),
        "README drift": ("The README names only files the repository holds, and its numbers are written by the code", "every file and number in the README found in the repository or its results"),
        "missing input": ("Every input is in the repository, or listed with its owner and checksum", "every file the code reads exists or is listed"),
        "no lock file": ("A lock file is committed and the README installs from it", "the lock file, and the install line that reads it"),
        "absolute path": ("Paths are relative to the repository root", "no drive letter or home folder in any file"),
        "undefined column": ("A data dictionary defines every column of every input and output", "the dictionary file, with a line for each column the code uses"),
        "no seed": ("Every random step has a fixed seed", "two runs give the same outputs"),
    }
    return [{"kind": k, "rule": text[k][0], "evidence": text[k][1]} for k in kinds]
    # END SOLUTION


# %%
try:
    policy = write_rules(par.kind.tolist())
except NotImplementedError:
    policy = [{k: r[k] for k in ("kind", "rule", "evidence")} for r in U.reference("reruns")["rules"]]
for r in policy:
    print(f"- {r['kind']}: {r['rule']}. Evidence: {r['evidence']}.")
U.check(len(policy) == len(par), "a rule for each kind of failure")

# %% [markdown]
# ## 3 · How each rule is enforced, and the automated check (7')
#
# A rule is enforced in one of three ways, each with a cost. Read them, and what a script can see of each failure.

# %%
print(pd.DataFrame(enf["mechanisms"]).T.to_string())
print()
for k, v in enf["machine_sees"].items():
    print(f"{k:>17}: {v}")

# %% [markdown]
# Here is a small automated check, `U.repo_lint`, run on the cargo-dwell repository a senior analyst sent last
# quarter. It looks only at the files.

# %%
lint = pd.DataFrame(U.repo_lint(U.DATA / "repos" / "cargo_dwell"))
print(lint.to_string(index=False))
U.check(set(lint.kind) == set(U.reference("reruns")["lint_cargo_dwell"]), "the check finds the five kinds a machine can see")

# %% [markdown]
# ✏️ **Exercise** · For each rule, choose how it is enforced: `automated check`, `template repository` or
# `reviewer checklist item`. Use the automated check where a script can see the failure; where it cannot, compare
# what the other two cost against the hours the kind loses.

# %%
def enforce(policy: list[dict]) -> list[dict]:
    # BEGIN SOLUTION
    by = {"manual step": "reviewer checklist item", "undefined column": "template repository"}
    return [{**r, "by": by.get(r["kind"], "automated check")} for r in policy]
    # END SOLUTION


# %%
try:
    policy = enforce(policy)
except NotImplementedError:
    by = {r["kind"]: r["by"] for r in U.reference("reruns")["rules"]}
    policy = [{**r, "by": by[r["kind"]]} for r in policy]
probs = U.policy_problems(policy)
print(pd.DataFrame(policy)[["kind", "by"]].to_string(index=False))
print("\n".join(probs) or "no problems")
U.check(not probs, "each rule has its evidence and a way to enforce it")

# %% [markdown]
# ## 4 · Hours saved, and the policy (5')
#
# For each rule: hours saved a quarter = hours lost × the share its mechanism prevents − reviewer minutes per re-run
# × 40 re-runs ÷ 60. Setup hours are paid once.
#
# ✏️ **Exercise** · Compute the hours saved by each rule, the setup hours, and the net hours in the first quarter
# and in each quarter after.

# %%
def savings(policy: list[dict], par: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    m = enf["mechanisms"]
    n = enf["reruns_per_quarter"]
    t = pd.DataFrame(policy).merge(par[["kind", "hours"]], on="kind")
    t["saved_h"] = [round(h * m[b]["prevents"] - m[b]["review_min"] * n / 60, 1) for h, b in zip(t.hours, t.by)]
    t["setup_h"] = [m[b]["setup_h"] for b in t.by]
    return t
    # END SOLUTION


# %%
try:
    sav = savings(policy, par)
except NotImplementedError:
    ref = U.reference("reruns")
    m = enf["mechanisms"]
    sav = pd.DataFrame(policy).merge(par[["kind", "hours"]], on="kind")
    sav["saved_h"] = sav.kind.map(ref["saved_hours_per_quarter"])
    sav["setup_h"] = [m[b]["setup_h"] for b in sav.by]
print(sav[["kind", "by", "hours", "saved_h", "setup_h"]].to_string(index=False))
first, later = sav.saved_h.sum() - sav.setup_h.sum(), sav.saved_h.sum()
print(f"\nnet hours: first quarter {first:.1f}, each quarter after {later:.1f}")
U.check(later > 0 and (sav.saved_h > 0).all(), "every rule saves more than it costs to run")
U.save("repository_policy.md", "# Repository policy of the analytics unit\n\n" +
       "\n".join(f"{i + 1}. **{r['rule']}.** Evidence: {r['evidence']}. Enforced by: {r['by']}."
                 for i, r in enumerate(sav.to_dict("records"))) +
       f"\n\nThe re-runs of last quarter lost {par.hours.sum():.1f} hours. The policy saves about {later:.0f} hours a "
       f"quarter after {sav.setup_h.sum():.0f} hours of setup.\n")

# %% [markdown]
# ## ✱ Stretch · A shorter policy
#
# If the analysts said seven rules are too many, which one would you drop? Use the table above: the hours it saves
# against the setup it needs.

# %% [markdown]
# ## Checkpoint
#
# 1. Absolute paths failed most often. Why do they not get the first rule?
#    <details><summary>Answer</summary>Each one cost a few minutes, about 1.3 hours in all. The four manual steps cost
#    about 9.8 hours: the policy follows the hours, not the count.</details>
# 2. Why is the manual-step rule a reviewer item and not an automated check?
#    <details><summary>Answer</summary>A script sees only the files, and the manual step happens outside them. Only a
#    reviewer who traces each figure to its line of code finds it.</details>
# 3. Why would a reviewer item for undefined columns cost more than it saves?
#    <details><summary>Answer</summary>Five minutes on each of 40 re-runs is over three hours a quarter, for a kind that
#    lost 1.2 hours. A template with the dictionary file in place costs four hours once.</details>
#
# **Carry forward.** `out/repository_policy.md`. Lab 1.4 starts from `data/guidelines_digest.json`.
