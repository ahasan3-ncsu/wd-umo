#!/usr/bin/env xonsh

tilts = [120]
temps = list(range(600,1300,100))

perm = [[x, y] for x in tilts for y in temps]

for i in perm:
    mkdir xeint_@(i[0])at@(i[1])
    cd xeint_@(i[0])at@(i[1])
    cp ../in.xenon in.xenon
    cp ../rdfmgRun.sh rdfmgRun.sh
    replicator.py -a @(i[0]) -t @(i[1]) -D int -i xenon -o xeint_@(i[0])at@(i[1])_ -n 5
    submitter.py in.xeint_*
    cd ../
