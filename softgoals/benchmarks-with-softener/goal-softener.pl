#!/usr/bin/perl -w

$fn = shift(@ARGV);

open IN, "< $fn" or die "Cannot open $fn";

$softgoalcount = 0;

while (<IN>) {
    print;
    if (m/:goal/) {
        last;
    }
}

while (<IN>) {
    if (m/\(/) {
        # defines a goal -- make it soft
        chomp;
        print "    (preference pref$softgoalcount $_)\n";
        $softgoalcount += 1;
    } else {
        # no ( so it's just the ) at the end of the goals
        print;
        last;
    }
}

while (<IN>) {
    if (m/:metric/) {
        last;
    }
    print;
}

if ($softgoalcount == 0) {
    print STDERR "No goals recognised -- check the pedantic formatting required of the PDDL\n";
    exit(1);
}

if ($softgoalcount == 1) {
    print "(:metric minimize (is-violated pref0))\n";
} else {
    print "(:metric minimize (+";
    for ($i = 0; $i < $softgoalcount; $i += 1) {
        print " (is-violated pref$i)";
    }
    print "))\n";
}

while (<IN>) { print; }

