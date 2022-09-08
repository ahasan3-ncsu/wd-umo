#!/usr/bin/env xonsh

tilts = [120, 130, 150, 190, 340, 350]
temps = list(range(600, 1300, 100))

perm = [[x, y] for x in tilts for y in temps]

for i in perm:
    mkdir 7mo_@(i[0])at@(i[1])
    cd 7mo_@(i[0])at@(i[1])
    cp ../in.grain in.grain
    cp ../sawtoothRun.sh sawtoothRun.sh
    ~/builds/illumine/scripts/replicator.py -a @(i[0]) -M 0.22 -t @(i[1]) -o u10mo_@(i[0])at@(i[1])_ -n 5
    ~/builds/illumine/scripts/submitter.py -d saw in.u10mo_*
    cd ../
