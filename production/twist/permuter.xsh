#!/usr/bin/env xonsh

tilts = [110, 230]
temps = list(range(600, 1300, 100))

perm = [[x, y] for x in tilts for y in temps]

for i in perm:
    mkdir twist_@(i[0])at@(i[1])
    cd twist_@(i[0])at@(i[1])
    cp ../in.twist in.twist
    cp ../sawtoothRun.sh sawtoothRun.sh
    ~/builds/illumine/scripts/twist_generator.py -a @(i[0]) -t @(i[1]) -i twist -o twist_@(i[0])at@(i[1])_ -n 5
    ~/builds/illumine/scripts/submitter.py saw in.twist_*
    cd ../
