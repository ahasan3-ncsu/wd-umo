#!/usr/bin/env python

import sys
import numpy as np

file = sys.argv[1]
with open(file, 'r') as f:
    jar = f.readlines()

jar = jar[2:]
foo = [[0 for i in range(3)] for j in range(6)]
for ii in range(4,7):
    tmp = jar[ii].split()
    for jj in range(6):
        foo[jj][ii-4] = float(tmp[jj + 1])

temp = [x for x in range(1000, 1300, 100)]
k = 8.617e-5
x = [1/k/t for t in temp]

for bar in foo:
    y = [np.log(d) for d in bar]
    m, b = np.polyfit(x, y, 1)
    print(np.exp(b), -m)
