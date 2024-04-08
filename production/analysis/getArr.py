#!/usr/bin/env python

import sys
import numpy as np

file = sys.argv[1]
with open(file, 'r') as f:
    jar = f.readlines()

jar = jar[2:]
foo = [[0 for i in range(7)] for j in range(5)]
for ii in range(7):
    tmp = jar[ii].split()
    for jj in range(5):
        foo[jj][ii] = float(tmp[jj])

temp = [x for x in range(600, 1300, 100)]
k = 8.617e-5
x = [1/k/t for t in temp]

for bar in foo:
    #print(bar)
    y = [np.log(d) for d in bar]
    m, b = np.polyfit(x, y, 1)
    print(np.exp(b), -m)
