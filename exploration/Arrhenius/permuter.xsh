#!/usr/bin/env xonsh

tilts = [120]
temps = list(range(600,1300,100))

perm = [[x, y] for x in tilts for y in temps]

for i in perm:
    mkdir umo_@(i[0])at@(i[1])
    cd umo_@(i[0])at@(i[1])
    cp ../in.grain in.grain
    cp ../rdfmgRun.sh rdfmgRun.sh
    replicator.py -a @(i[0]) -M 0.16 -t @(i[1]) -o umo_@(i[0])at@(i[1])_ -n 5
    submitter.py in.umo_*
    cd ../
