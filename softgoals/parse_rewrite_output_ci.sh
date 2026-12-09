#!/bin/sh
# $1 - log file


gawk 'BEGIN {bd = 1;} {if (substr($0,1,11) == "Dispatching") {bd=0;} if (bd == 1) {print $0;}}' $1 > $1.noci


solved=`grep "Solution Found" $1.noci`
unsolvable=`grep "Problem Unsolvable" $1.noci`
timeout=`grep "TIMEOUT" $1.noci`
stime=`grep "; Time [0-9]*" $1.noci | awk '{print $3;}' `
generated=`grep "Nodes Generated: [0-9]*" $1.noci | awk '{print $4;}'`
expanded=`grep "Nodes Expanded: [0-9]*" $1.noci | awk '{print $4;}'`
evaluated=`grep  "Nodes Evaluated: [0-9]*" $1.noci | awk '{print $4;}'`
makespan=`tail -1 $1.noci | awk '{print $1 + substr($(NF-2),2);}'`
metareasoning_time=`grep "Metareasoning time (not discounted): [0-9]*" $1.noci | awk '{print $6;}'`
disc_time=`grep "Discounted time: [0-9]*" $1.noci | awk '{print $4;}'`
metric=`grep "; Metric value [0-9]*" $1.noci | awk '{print $4;}' `



echo $1__fakeci_False,$solved,$unsolvable,$stime,$generated,$expanded,$evaluated,$makespan,$metareasoning_time,$disc_time,$timeout,$metric

solved=`grep "Solution Found" $1`
unsolvable=`grep "Problem Unsolvable" $1`
timeout=`grep "TIMEOUT" $1`
stime=`grep "; Time [0-9]*" $1 | awk '{print $3;}' `
generated=`grep "Nodes Generated: [0-9]*" $1 | awk '{print $4;}'`
expanded=`grep "Nodes Expanded: [0-9]*" $1 | awk '{print $4;}'`
evaluated=`grep  "Nodes Evaluated: [0-9]*" $1 | awk '{print $4;}'`
makespan=`tail -1 $1 | awk '{print $1 + substr($(NF-2),2);}'`
metareasoning_time=`grep "Metareasoning time (not discounted): [0-9]*" $1 | awk '{print $6;}'`
disc_time=`grep "Discounted time: [0-9]*" $1 | awk '{print $4;}'`
metric=`grep "; Metric value [0-9]*" $1 | awk '{print $4;}' `



echo $1__fakeci_True,$solved,$unsolvable,$stime,$generated,$expanded,$evaluated,$makespan,$metareasoning_time,$disc_time,$timeout,$metric

