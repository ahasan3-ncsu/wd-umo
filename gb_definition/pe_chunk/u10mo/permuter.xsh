#!/usr/bin/env xonsh

tilts = [120, 130, 150, 190, 340, 350]
temps = list(range(600, 1300, 100))

perm = [[x, y] for x in tilts for y in temps]

for i in perm:
    mkdir 10mo_@(i[0])at@(i[1])
    cd 10mo_@(i[0])at@(i[1])
    cp ../in.grain in.grain
    cp ../sawtoothRun.sh sawtoothRun.sh
    ~/builds/illumine/scripts/replicator.py -a @(i[0]) -M 0.22 -t @(i[1]) -o 10mo_@(i[0])at@(i[1])_ -n 1
    ~/builds/illumine/scripts/submitter.py saw in.10mo_*
    cd ../
