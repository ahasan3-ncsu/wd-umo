#!/usr/bin/env xonsh

tilts = [110, 130, 190, 350]
temps = list(range(600, 1300, 100))

perm = [[x, y] for x in tilts for y in temps]

for i in perm:
    mkdir asym_@(i[0])at@(i[1])
    cd asym_@(i[0])at@(i[1])
    cp ../in.asym in.asym
    cp ../sawtoothRun.sh sawtoothRun.sh
    ~/builds/illumine/scripts/asym_generator.py -a @(i[0]) -t @(i[1]) -i asym -o asym_@(i[0])at@(i[1])_ -n 5
    ~/builds/illumine/scripts/submitter.py saw in.asym_*
    cd ../
