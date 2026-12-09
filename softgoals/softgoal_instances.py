from collections import defaultdict
import os
import platform
import glob

hostname = platform.node()

domains = defaultdict(list)

cwd = os.getcwd()




name = "depots"
dir = os.path.join(cwd,"softgoals","benchmarks-with-softener","ipc3soft","depots")
for domain_file in glob.glob(os.path.join(dir,"tight*domain.pddl")):
	problem_file = domain_file.replace("domain","problem")
	domains[name].append((domain_file,problem_file))

name = "driverlog"
dir = os.path.join(cwd,"softgoals","benchmarks-with-softener","ipc3soft","driverlog")
for domain_file in glob.glob(os.path.join(dir,"tight*domain.pddl")):
	problem_file = domain_file.replace("domain","problem")
	domains[name].append((domain_file,problem_file))

name = "rovers"
dir = os.path.join(cwd,"softgoals","benchmarks-with-softener","ipc3soft","rovers")
for domain_file in glob.glob(os.path.join(dir,"tight*domain.pddl")):
	problem_file = domain_file.replace("domain","problem")
	domains[name].append((domain_file,problem_file))	

name = "trucks"
dir = os.path.join(cwd,"softgoals","benchmarks-with-softener","ipc3soft","trucks")
for domain_file in glob.glob(os.path.join(dir,"tight*domain.pddl")):
	problem_file = domain_file.replace("domain","problem")
	domains[name].append((domain_file,problem_file))	

name = "zenotravel"
dir = os.path.join(cwd,"softgoals","benchmarks-with-softener","ipc3soft","zenotravel")
for domain_file in glob.glob(os.path.join(dir,"tight*domain.pddl")):
	problem_file = domain_file.replace("domain","problem")
	domains[name].append((domain_file,problem_file))	

name = "satellite"
dir = os.path.join(cwd,"softgoals","benchmarks-with-softener","ipc3soft","satellite")
for domain_file in glob.glob(os.path.join(dir,"tight*domain.pddl")):
	problem_file = domain_file.replace("domain","problem")
	domains[name].append((domain_file,problem_file))				

planner = os.path.join(cwd,"softgoals","static","rewrite-no-lp")
configurations = []
#configurations.append( ("ijcai","--deadline-aware-open-list IJCAI --forbid-self-overlapping-actions") )




default_cmd_params = "--optimise --real-to-plan-time-multiplier 1 --multiply-TILs-by 1  --add-weighted-f-value-to-Q -0.001 --min-probability-failure 0.001 --slack-from-heuristic --forbid-self-overlapping-actions --deadline-aware-open-list IJCAI --ijcai-gamma 0.1  --time-aware-heuristic 1 --build-heuristic-to-all-soft-goals"


def add_config(configurations, expansions_per_second, 
			   use_soft_goals_heuristic=True,
			   ecr_resolution=1,
			   dispatch_strawman=False,
			   give_up_best_cost_min_agreement=5,
			   give_up_best_cost_voters=10,
			   continual_improvement=False):
	if expansions_per_second is not None:
		cmd_params = default_cmd_params + \
		" --time-based-on-expansions-per-second " + str(expansions_per_second) + \
		" --calculate-Q-interval " + str(expansions_per_second) + \
		" --icaps-for-n-expansions " + str(expansions_per_second) + \
		" --ijcai-t_u " + str(expansions_per_second) 
		name = "softgoals__eps_" + str(expansions_per_second)
	else:
		cmd_params = default_cmd_params + " --include-metareasoning-time " + \
		" --calculate-Q-interval 10 " + \
		" --icaps-for-n-expansions 10 " + \
		" --ijcai-t_u 10 "
		name = "softgoals__eps_RT" 

	if continual_improvement:
		cmd_params = cmd_params + " --use-dispatcher BestSolutionExpiry "
		name = name + "__ci_True"
	else:
		name = name + "__ci_False"

	cmd_params = cmd_params + "  --ecr-resolution " + str(ecr_resolution) + " "
	name = name + "__ecr_" + str(ecr_resolution) 


	if use_soft_goals_heuristic:
		cmd_params += " --open-list-uses-DCLSTs --value-types CostQ "
		name = name +  "__softgoalsheuristic_" + str(use_soft_goals_heuristic)

	if dispatch_strawman:
		cmd_params += ""
		name += "__dispatch-strawman_True"
	else:
		cmd_params += " --give-up-best-cost-min-agreement " + str(give_up_best_cost_min_agreement) + " --give-up-best-cost-voters " + str(give_up_best_cost_voters)
		name += "__dispatch-strawman_False__giveupbestcostminagreement_" + str(give_up_best_cost_min_agreement) +\
			  "__giveupbestcostvoters_" + str(give_up_best_cost_voters)
	
	cmd = planner + "  " + cmd_params
	configurations.append( (name, cmd) )

#for expansions_per_second in [10, 20, 50, 100, 200, 300, 500, 1000]:
for expansions_per_second in [None]:#10, 20, 50, 100]:
	# add_config(configurations, expansions_per_second, use_soft_goals_heuristic=False, ecr_resolution=1, dispatch_strawman=True)
	# add_config(configurations, expansions_per_second, use_soft_goals_heuristic=True, ecr_resolution=1, dispatch_strawman=True)
	add_config(configurations, expansions_per_second, use_soft_goals_heuristic=False, ecr_resolution=1, dispatch_strawman=True, continual_improvement=True)
	add_config(configurations, expansions_per_second, use_soft_goals_heuristic=True, ecr_resolution=1, dispatch_strawman=True, continual_improvement=True)
		


	# add_config(configurations, expansions_per_second, ecr_resolution=5, dispatch_st
	# # MCTS
	# for mcts_fo in ['Mean', 'Max', 'PowerMean(4)']:
	# 	for mcts_so in ['Mean', 'Max', 'PowerMean(4)']:
	# 		for mcts_c in [0, 0.1, 1]:
	# 			for mcts_random_walk_length in [0, 5]:
	# 				for mcts_best_open_list in [False, True]:
	# 					#add_config(configurations, expansions_per_second, dispatch=False, mcts=True, mcts_c=mcts_c, mcts_fo=mcts_fo, mcts_random_walk_length=mcts_random_walk_length, mcts_best_open_list=mcts_best_open_list)
	# 					for dispatch_threshold in [0.001, 0.01, 0.1]:
	# 						add_config(configurations, expansions_per_second, dispatch=True, dispatch_threshold=dispatch_threshold, mcts=True, mcts_c=mcts_c, mcts_fo=mcts_fo, mcts_so=mcts_so, mcts_random_walk_length=mcts_random_walk_length, mcts_best_open_list=mcts_best_open_list)
	# 	# 	add_config(configurations, expansions_per_second, dispatch=True, mcts=True, dispatch_threshold=dispatch_threshold, mcts_c=mcts_c, mcts_fo='Mean', mcts_so='Mean')		
	# 	# 	add_config(configurations, expansions_per_second, dispatch=True, mcts=True, dispatch_threshold=dispatch_threshold, mcts_c=mcts_c, mcts_fo='Mean', mcts_so='Max')		
	# 	# 	add_config(configurations, expansions_per_second, dispatch=True, mcts=True, dispatch_threshold=dispatch_threshold, mcts_c=mcts_c, mcts_fo='Max', mcts_so='Mean')		
	# 	# 	add_config(configurations, expansions_per_second, dispatch=True, mcts=True, dispatch_threshold=dispatch_threshold, mcts_c=mcts_c, mcts_fo='Max', mcts_so='Max')		
	


for d in domains:
	for (i,(dom,prob)) in enumerate(domains[d]):
		assert(os.path.isfile(dom))
		assert(os.path.isfile(prob))
		probdir = prob.split("/")[-1].replace(".pddl","")
		os.makedirs("res/" + d + "/" + probdir)
		for cname,c in configurations:  
			if cname[:5] == "naive":
				#print("(ulimit -t 200; " + c + " " + os.path.join(cwd,dom) + " " + os.path.join(cwd,prob) + " " + os.path.join(cwd,"res",d,str(i),cname) + " >& " + os.path.join(cwd,"res",d,str(i),cname + ".log)"))
				print(c + " " + os.path.join(cwd,dom) + " " + os.path.join(cwd,prob) + " " + os.path.join(cwd,"res",d,probdir,cname) + " " + os.path.join(cwd,"res",d,probdir,cname + ".log"))
			else:
				#print("(ulimit -t 200; " + c + " " + os.path.join(cwd,dom) + " " + os.path.join(cwd,prob) + " >& " + os.path.join(cwd,"res",d,str(i),cname + ".log)"))
				print(c + " " + os.path.join(cwd,dom) + " " + os.path.join(cwd,prob) + " " + os.path.join(cwd,"res",d,probdir,cname + ".log") + " " + os.path.join(cwd, "softgoals", "parse_rewrite_output_ci.sh"))


