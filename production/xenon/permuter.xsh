#!/usr/bin/env xonsh

tilts = [120, 130, 150, 190, 340, 350]
temps = list(range(600, 1300, 100))

perm = [[x, y] for x in tilts for y in temps]

for i in perm:
    mkdir xesub_@(i[0])at@(i[1])
    cd xesub_@(i[0])at@(i[1])
    cp ../in.xesub in.xesub
    cp ../rdfmgRun.sh rdfmgRun.sh
    ~/builds/illumine/scripts/replicator.py -a @(i[0]) -t @(i[1]) -i xesub -o xesub_@(i[0])at@(i[1])_ -n 5
    ~/builds/illumine/scripts/submitter.py rdf in.xesub_*
    cd ../
