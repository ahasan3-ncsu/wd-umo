#!/usr/bin/env xonsh

comps = [0.00, 0.16, 0.22, 0.25, 1.00]
temps = list(range(600, 1300, 100))

perm = [[x, y] for x in comps for y in temps]

for i in perm:
    mkdir nogb_@(i[0])at@(i[1])
    cd nogb_@(i[0])at@(i[1])
    cp ../in.plain in.plain
    cp ../sawtoothRun.sh sawtoothRun.sh
    ~/builds/illumine/scripts/replicator.py -a 100 -M @(i[0]) -t @(i[1]) -i plain -o nogb_@(i[0])at@(i[1])_ -n 5
    ~/builds/illumine/scripts/submitter.py saw in.nogb_*
    cd ../
