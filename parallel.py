import multiprocessing
import time
import random
import sys
import subprocess
import sys
import os
import argparse
import resource
import shlex
import tempfile

TIMEOUT = 1800
MEMLIMIT = 4 * 1024 * 1024 * 1024
NUM_PROCESSES = 1

parser = argparse.ArgumentParser(description='Run processes in parallel')
parser.add_argument('--filename', action='store', dest='filename', type=str, help='name of file with list of commands to run')
parser.add_argument('--num_processes', type=int, dest='num_processes', default=NUM_PROCESSES, help='number of processes to use')
parser.add_argument('--timeout', type=int, dest='timeout', default=TIMEOUT, help='process timeout in seconds')
parser.add_argument('--memlimit', type=int, dest='memlimit', default=MEMLIMIT, help='memory limit in bytes')

from functools import partial

def run_command(cmd, memlimit, timeout):
	cmd_args = shlex.split(cmd)
	outfile_name = cmd_args[-2]
	parser_cmd = cmd_args[-1]
	torun = cmd_args[:-2]
	with open(outfile_name, "w") as outfile:
		with tempfile.TemporaryDirectory() as tmpd:
			t1 = time.time()
			print(cmd + "started " + str(t1))
			try:
				resource.setrlimit(resource.RLIMIT_AS, (memlimit, resource.RLIM_INFINITY))
				resource.setrlimit(resource.RLIMIT_CPU, (timeout, resource.RLIM_INFINITY))
				subprocess.call(torun, cwd=tmpd, stdout=outfile, stderr=outfile)
			except Exception as exc:
				print(cmd + 'CAUGHT EXCEPTION: ' + str(exc))
				outfile.write('CAUGHT EXCEPTION: ' + str(exc))
				raise
			t2 = time.time()
			print("ended " + str(t2) + " --- took " + str(t2 - t1))
			if t2 - t1 > timeout:
				outfile.write("\nTIMEOUT")
			outfile.flush()
			with open(outfile_name + ".csv", "w") as outfile_csv:
				subprocess.call([parser_cmd, outfile_name], cwd=tmpd, stdout=outfile_csv, stderr=outfile)
	subprocess.call(["rm", outfile_name])

def read_and_execute(filename, args):
	with open(filename, "r") as f:
		cmds = f.readlines()

	worker = partial(run_command, memlimit=args.memlimit, timeout=args.timeout)
	with multiprocessing.Pool(args.num_processes) as pool:
		pool.map(worker, cmds, args.num_processes)

if __name__ == '__main__':
	multiprocessing.freeze_support()
	args = parser.parse_args()
	read_and_execute(args.filename, args)










