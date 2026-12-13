import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.stats import wilcoxon

df = pd.read_csv("softgoals/per_problem_with_stdev.csv")

per_problem = (
    df.groupby(["domain", "problem", "tight", "planner"], as_index=False)["score"].mean()
      .pivot(index=["domain", "problem", "tight"], columns="planner", values="score")
      .dropna()  # keep only problems where all planners have data
)

per_problem["dS"] = per_problem["B"] - per_problem["S"]
per_problem["dSC"] = per_problem["B"] - per_problem["SC"]
per_problem["dBC"] = per_problem["B"] - per_problem["BC"]

comparisons = [("S", "B"), ("SC", "BC"), ("BC", "B"), ("SC", "S")]
for better, worse in comparisons:
    x, y = per_problem[better], per_problem[worse]
    stat, p = wilcoxon(x, y, alternative="less")
    print(f"\n{better} vs {worse}: p-value = {p}")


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


idx = pd.IndexSlice
mean_cols = [("mean", c) for c in ["dS", "dSC", "dBC"]]

def bold_best(row):
    vals = row.round(2)          # compare what is actually printed
    best = vals.max()            # d = B - X, so larger = bigger improvement over B
    return ["font-weight: bold;" if (v == best and best > 0) else "" for v in vals]

styler = (
    ttt.style
       .format("{:.2f}")
       .apply(bold_best, axis=1, subset=idx[:, mean_cols])
)

latex = styler.to_latex(convert_css=True, hrules=True,
                        multirow_align="t", multicol_align="c")
print(latex)


# ttt.to_latex("softgoals/results.tex", float_format="%.2f", multirow=True, multicolumn=True)


















out_dir = Path("plots")
out_dir.mkdir(exist_ok=True)

STD_COL = "stdev"  # <- the name of the stdev column in your CSV

stats = (
    df.groupby(["domain", "problem", "tight", "planner"], as_index=False)
      .agg(mean=("score", "mean"), std=(STD_COL, "mean"))
)
stats["std"] = stats["std"].fillna(0)



planners = ["B", "S", "BC", "SC"]
styles = {
    "B":  dict(color="tab:blue",   linestyle="-",  marker="o"),
    "S":  dict(color="tab:orange", linestyle="-",  marker="s"),
    "BC": dict(color="tab:blue",   linestyle="--", marker="o"),
    "SC": dict(color="tab:orange", linestyle="--", marker="s"),
}


plt.rcParams.update({
    'font.size': 14,
    'axes.titlesize': 18,
    'axes.labelsize': 16,
    'xtick.labelsize': 12,
    'ytick.labelsize': 12,
    'legend.fontsize': 12,
    'figure.titlesize': 20,
})

for (domain, problem), g in stats.groupby(["domain", "problem"]):
    fig, ax = plt.subplots(figsize=(6, 4))

    for planner in planners:
        s = g[g["planner"] == planner].sort_values("tight")
        if s.empty:
            continue
        ax.plot(s["tight"], s["mean"], label=planner, **styles[planner])
        ax.fill_between(
            s["tight"],
            s["mean"] - s["std"],
            s["mean"] + s["std"],
            color=styles[planner]["color"],
            alpha=0.12,
        )

    ax.set_title(f"{domain} / {problem}", fontsize=18)
    ax.set_xlabel("Tightness", fontsize=14)
    ax.set_ylabel("Unsatisfied Soft Goals", fontsize=14)
    ax.set_xticks(sorted(g["tight"].unique()))
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()

    safe_name = f"{domain}_{problem}".replace("/", "_").replace(" ", "_")
    fig.savefig(out_dir / f"{safe_name}.png", dpi=150)
    plt.close(fig)  # avoids piling up open figures with many problems

    print(f"\\includegraphics[width=\linewidth]{{plots/{safe_name}.png}}")