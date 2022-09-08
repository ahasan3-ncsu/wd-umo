#!/usr/bin/env xonsh

tilts = [120, 150, 190, 310, 350, 430]
temps = [600, 800, 1000, 1200]

perm = [[x, y] for x in tilts for y in temps]

for i in perm:
    mkdir pMo_@(i[0])at@(i[1])
    cd pMo_@(i[0])at@(i[1])
    cp ../in.grain in.grain
    cp ../rdfmgRun.sh rdfmgRun.sh
    replicator.py -a @(i[0]) -M 1 -t @(i[1]) -o pMo_@(i[0])at@(i[1])_ -n 5
    submitter.py in.pMo_*
    cd ../
