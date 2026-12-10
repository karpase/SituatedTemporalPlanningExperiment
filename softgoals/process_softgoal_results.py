import csv
from collections import defaultdict
import glob
import statistics
import sys
import pandas as pd
import numpy as np
from scipy.stats import wilcoxon
from statsmodels.stats.multitest import multipletests


# from sympy import Domain

data =  defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: list()))))
filespec = "results.sg.*.csv"

tight_vals = set()
confs = set()

config_name = {}

for filename in glob.glob(filespec):
    with open(filename, newline='') as csvfile:
        spamreader  = csv.reader(csvfile)
        for row in spamreader:
            #print(row)
            dpc = row[0].split("/")
            dom = dpc[-3]
            prob = dpc[-2]
            prob_args = prob.split("__")
            tightf = prob_args[1].split("_")
            if len(tightf) == 1:
                tight = float(tightf[0])
            else:
                tight = float(tightf[0]) / float(tightf[1])
            tight_vals.add(tight)
            probname = prob_args[2]

            conf = dpc[-1]
            conf_args = conf.split("__")
            conf_args_dict = {}
            for arg in conf_args[1:]:
                kv = arg.split("_")
                conf_args_dict[kv[0]] = kv[1]
            
            
            conf_only = "_".join(conf_args[2:])
            confs.add(conf_only)
            solved = "Found" in row[1] or "Plan valid" in row[1]
            #print(dom, prob, conf_args_dict, eps, metric)
            # if solved:
            #     makespan = float("0" + row[7])
            #     mr_time = float("0" + row[8])            
            #     total_time = float("0" + row[9])       
            #print(dom, eps, conf, prob, solved)
            if solved:
                metric = float(row[-1].split(" ")[-1])
                data[dom][probname][tight][conf_only].append(metric)

# print("conf", ",", end="")
# for conf in sorted(list(confs)):
#     print(conf, ",", end="")
# print("")    

# for tight in sorted(list(tight_vals)):
#     print("\\multicolumn{4}{|c|}{tight=" + str(tight) + "}", end=" & ")
# print("\\\\")

conf_map = {
    "ci_False_ecr_1_dispatch-strawman_True.log": "B",
    "ci_False_ecr_1_softgoalsheuristic_True_dispatch-strawman_True.log" : "S",
    "ci_True_ecr_1_dispatch-strawman_True.log": "BC",
    "ci_True_ecr_1_softgoalsheuristic_True_dispatch-strawman_True.log" : "SC"
}



wins = defaultdict(lambda: defaultdict( lambda: defaultdict(lambda: 0)))

for dom in data.keys():
    for tight in sorted(list(tight_vals)):
        for prob in data[dom].keys():
            best_value = min([statistics.mean(data[dom][prob][tight][conf]) for conf in confs if data[dom][prob][tight][conf] is not None])
            for conf in sorted(list(confs)):
                if statistics.mean(data[dom][prob][tight][conf]) == best_value:
                    wins[dom][tight][conf] = wins[dom][tight][conf] + 1
                
        
print("BEST")
for dom in data.keys():
    print(dom + " (" + str(len(data[dom])) + ")", end=", ")
    print( ",".join(map(str, sorted(list(tight_vals))))  )        
    for conf in sorted(list(confs)):
        print(conf_map[conf], end=", ")
        for tight in sorted(list(tight_vals)):
            print(wins[dom][tight][conf], end=", ")
        print("")


            
            
            

            



print("Detailed Results")
for dom in data.keys():
    # print("\\hline")
    # print("inst\\# & \\multicolumn{4}{|c|}{{\\sc " + dom + "}}\\\\")
    # print("\\hline")
    print("Domain: " + dom)
    for prob in data[dom].keys():
        print("\t", str(prob), end=",")
        print( ",".join(map(str, sorted(list(tight_vals))))  )

        for conf in sorted(list(confs)):
            print("\t\t", conf_map[conf], end=",")
            for tight in sorted(list(tight_vals)):
            # best_value = min([statistics.mean(data[dom][prob][tight][conf]) for conf in confs if data[dom][prob][tight][conf] is not None] + [float('inf')])
            
                #print(config_name.get(conf, conf), end=",")
                if len(data[dom][prob][tight][conf]) == 1:
                    data_str = f"{statistics.mean(data[dom][prob][tight][conf]):.2f}"
                elif len(data[dom][prob][tight][conf]) > 0:
                    data_str = f"{statistics.mean(data[dom][prob][tight][conf]):.2f} ({statistics.stdev(data[dom][prob][tight][conf]):.2f})"
                else:
                    data_str = "N/A"
                print(data_str, end=",")
            print("")
                # if statistics.mean(data[dom][prob][tight][conf]) == best_value:
                #     print("\\textbf{" + data_str + "}", end=" & ")
                # else:
                #     print(data_str, end=" & ")
        # print("\\\\")
# print(data)



df = pd.DataFrame(columns=("domain", "problem", "tight", "planner", "score"))

for dom in data.keys():
    # print("\\hline")
    # print("inst\\# & \\multicolumn{4}{|c|}{{\\sc " + dom + "}}\\\\")
    # print("\\hline")
    # print("Domain: " + dom)
    for prob in data[dom].keys():
        # print("\t", str(prob), end=",")
        # print( ",".join(map(str, sorted(list(tight_vals))))  )

        for tight in sorted(list(tight_vals)):
            for conf in sorted(list(confs)):
            # print("\t\t", conf_map[conf], end=",")
            
            # best_value = min([statistics.mean(data[dom][prob][tight][conf]) for conf in confs if data[dom][prob][tight][conf] is not None] + [float('inf')])
            
                #print(config_name.get(conf, conf), end=",")
                if len(data[dom][prob][tight][conf]) > 0:
                    df.loc[len(df)] = [dom, prob, tight, conf_map[conf], statistics.mean(data[dom][prob][tight][conf])]
                    # df.index = df.index + 1  # shifting index
                    # df = df._set_value(index=len(df), col='qty1', value=10.0)

                    # print(dom, prob, tight, conf_map[conf], statistics.mean(data[dom][prob][tight][conf]))
df.sort_index()
print(df)       

# 1. Average runs within each (domain, problem, planner)
per_problem = (
    df.groupby(["domain", "problem", "tight", "planner", ], as_index=False)["score"].mean()
      .pivot(index=["domain", "problem", "tight"], columns="planner", values="score")
      .dropna()  # keep only problems where all planners have data
)            

print(per_problem)

# 2. Log-transform so differences become log-ratios (scale-free across domains).
#    Requires score > 0; if you have zeros, add a small epsilon first.
log_scores = np.log(per_problem + 1e-6)  # add small epsilon to avoid log(0)

print(log_scores)

# 3. The four one-sided comparisons: (hypothesized better, hypothesized worse)
comparisons = [("S", "B"), ("SC", "BC"), ("BC", "B"), ("SC", "S")]

rng = np.random.default_rng(0)

def bootstrap_ci(diffs, n_boot=10_000, alpha=0.05):
    meds = [np.median(rng.choice(diffs, size=len(diffs), replace=True))
            for _ in range(n_boot)]
    return np.quantile(meds, [alpha / 2, 1 - alpha / 2])

rows = []
for better, worse in comparisons:
    x, y = log_scores[better], log_scores[worse]
    # H1: better < worse (lower is better)
    stat, p = wilcoxon(x, y, alternative="less")
    diffs = (x - y).to_numpy()
    lo, hi = bootstrap_ci(diffs)
    rows.append({
        "comparison": f"{better} < {worse}",
        "n_problems": len(diffs),
        "median_ratio": np.exp(np.median(diffs)),  # <1 means 'better' wins
        "ci95_low": np.exp(lo),
        "ci95_high": np.exp(hi),
        "p_raw": p,
    })

res = pd.DataFrame(rows)


# 4. Holm correction across the 4 tests
res["p_holm"] = multipletests(res["p_raw"], method="holm")[1]
print(res.round(4).to_string(index=False))

# 5. Optional: per-domain consistency check (descriptive, no correction needed
#    if you only use it to show direction)
for better, worse in comparisons:
    d = (log_scores[better] - log_scores[worse]).groupby(level="domain").median()
    print(f"\n{better} vs {worse}: median ratio per domain")
    print(np.exp(d).round(3).to_string())    

print(res)