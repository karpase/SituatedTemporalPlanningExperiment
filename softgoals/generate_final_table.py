import pandas as pd

df = pd.read_csv("softgoals/per_problem_with_stdev.csv")

per_problem = (
    df.groupby(["domain", "problem", "tight", "planner"], as_index=False)["score"].mean()
      .pivot(index=["domain", "problem", "tight"], columns="planner", values="score")
      .dropna()  # keep only problems where all planners have data
)

per_problem["dS"] = per_problem["B"] - per_problem["S"]
per_problem["dSC"] = per_problem["B"] - per_problem["SC"]
per_problem["dBC"] = per_problem["B"] - per_problem["BC"]

# Make `tight` a string so it can share a level with the placeholder "all"
per_problem = per_problem.reset_index()
per_problem["tight"] = per_problem["tight"].astype(str)
per_problem = per_problem.set_index(["domain", "problem", "tight"])

cols = ["dS", "dSC", "dBC"]
names = ["domain", "tight"]

def summarize(grouped):
    return pd.concat([grouped[cols].mean(), grouped[cols].std()],
                     axis=1, keys=["mean", "std"])

# domain x tight (already 2-level)
t = summarize(per_problem.groupby(level=["domain", "tight"]))

# per domain -> add tight="all"
dt = summarize(per_problem.groupby(level="domain"))
dt.index = pd.MultiIndex.from_arrays([dt.index, ["all"] * len(dt)], names=names)

# per tight -> add domain="all"
tt = summarize(per_problem.groupby(level="tight"))
tt.index = pd.MultiIndex.from_arrays([["all"] * len(tt), tt.index], names=names)

# overall -> ("all", "all")
overall = pd.concat([per_problem[cols].mean(), per_problem[cols].std()],
                    keys=["mean", "std"]).to_frame().T
overall.columns.names = t.columns.names
overall.index = pd.MultiIndex.from_tuples([("all", "all")], names=names)


# Per-domain rows: each domain's tight rows followed by its ("domain", "all") row.
# "all" sorts after "0.5"..."1.0" as a string, so sort_index puts it last in each domain.
by_domain = pd.concat([t, dt]).sort_index()

# Per-tight rows and the overall row go at the bottom, under domain="all".
bottom = pd.concat([tt, overall])

ttt = pd.concat([by_domain, bottom])
print(ttt)
ttt.to_latex("softgoals/results.tex", float_format="%.2f", multirow=True, multicolumn=True)