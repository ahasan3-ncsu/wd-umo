#!/usr/bin/env xonsh

tilts = [110, 130, 190, 350]
#temps = list(range(600, 1300, 100))

#perm = [[x, y] for x in tilts for y in temps]

for i in tilts:
    #cd asym_@(i[0])at@(i[1])
    ../diffuCal.py asym_@(i)at*/clf_slopes*
    #cd ../
