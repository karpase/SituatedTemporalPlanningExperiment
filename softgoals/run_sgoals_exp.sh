#!/bin/sh

rm -fr res/*

python3 softgoals/softgoal_instances.py > sgoals.txt
python3 parallel.py --filename sgoals.txt --num_processes 15 --timeout 600
./collect_cope_results.sh > results.sg.1.csv
mv res res.1
mkdir res

python3 softgoals/softgoal_instances.py > sgoals.txt
python3 parallel.py --filename sgoals.txt --num_processes 15 --timeout 600
./collect_cope_results.sh > results.sg.2.csv
mv res res.2
mkdir res

python3 softgoals/softgoal_instances.py > sgoals.txt
python3 parallel.py --filename sgoals.txt --num_processes 15 --timeout 600
./collect_cope_results.sh > results.sg.3.csv
mv res res.3
mkdir res

python3 softgoals/softgoal_instances.py > sgoals.txt
python3 parallel.py --filename sgoals.txt --num_processes 15 --timeout 600
./collect_cope_results.sh > results.sg.4.csv
mv res res.4
mkdir res

python3 softgoals/softgoal_instances.py > sgoals.txt
python3 parallel.py --filename sgoals.txt --num_processes 15 --timeout 600
./collect_cope_results.sh > results.sg.5.csv
mv res res.5
mkdir res

python3 softgoals/softgoal_instances.py > sgoals.txt
python3 parallel.py --filename sgoals.txt --num_processes 15 --timeout 600
./collect_cope_results.sh > results.sg.6.csv
mv res res.6
mkdir res

python3 softgoals/softgoal_instances.py > sgoals.txt
python3 parallel.py --filename sgoals.txt --num_processes 15 --timeout 600
./collect_cope_results.sh > results.sg.7.csv
mv res res.7
mkdir res

python3 softgoals/softgoal_instances.py > sgoals.txt
python3 parallel.py --filename sgoals.txt --num_processes 15 --timeout 600
./collect_cope_results.sh > results.sg.8.csv
mv res res.8
mkdir res

python3 softgoals/softgoal_instances.py > sgoals.txt
python3 parallel.py --filename sgoals.txt --num_processes 15 --timeout 600
./collect_cope_results.sh > results.sg.9.csv
mv res res.9
mkdir res

python3 softgoals/softgoal_instances.py > sgoals.txt
python3 parallel.py --filename sgoals.txt --num_processes 15 --timeout 600
./collect_cope_results.sh > results.sg.10.csv
mv res res.10
mkdir res
