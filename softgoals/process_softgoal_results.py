import csv
from collections import defaultdict
import glob
import statistics
import sys

data =  defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: list()))))
filespec = "results.softgoalsRT.*.csv"

eps_vals = set()
confs = set()

config_name = {}

for filename in glob.glob(filespec):
    with open(filename, newline='') as csvfile:
        spamreader  = csv.reader(csvfile)
        for row in spamreader:
            #print(row)
            dpc = row[0].split("/")
            dom = dpc[-3]
            prob = int(dpc[-2])
            conf = dpc[-1]
            conf_args = conf.split("__")
            conf_args_dict = {}
            for arg in conf_args[1:]:
                kv = arg.split("_")
                conf_args_dict[kv[0]] = kv[1]
            eps = conf_args_dict['eps']
            eps_vals.add(eps)
            conf_only = "_".join(conf_args[2:])
            confs.add(conf_only)
            solved = "Found" in row[1] or "Plan valid" in row[1]
            metric = float(row[-1].split(" ")[-1])
            #print(dom, prob, conf_args_dict, eps, metric)
            # if solved:
            #     makespan = float("0" + row[7])
            #     mr_time = float("0" + row[8])            
            #     total_time = float("0" + row[9])       
            #print(dom, eps, conf, prob, solved)
            if solved:
                data[dom][prob][eps][conf_only].append(metric)

print("conf", ",", end="")
for conf in sorted(list(confs)):
    print(conf, ",", end="")
print("")    

for eps in sorted(list(eps_vals)):
    print("\\multicolumn{4}{|c|}{EPS=" + str(eps) + "}", end=" & ")
print("\\\\")

for dom in data.keys():
    print("\\hline")
    print("inst\\# & \\multicolumn{4}{|c|}{{\\sc " + dom + "}}\\\\")
    print("\\hline")
    for prob in data[dom].keys():
        print(str(prob), end=" & ")
        for eps in sorted(list(eps_vals)):
            best_value = min([statistics.mean(data[dom][prob][eps][conf]) for conf in confs if data[dom][prob][eps][conf] is not None] + [float('inf')])
            for conf in sorted(list(confs)):
                #print(config_name.get(conf, conf), end=",")
                data_str = f"{statistics.mean(data[dom][prob][eps][conf]):.2f} ({statistics.stdev(data[dom][prob][eps][conf]):.2f})"
                if statistics.mean(data[dom][prob][eps][conf]) == best_value:
                    print("\\textbf{" + data_str + "}", end=" & ")
                else:
                    print(data_str, end=" & ")
        print("\\\\")
# print(data)