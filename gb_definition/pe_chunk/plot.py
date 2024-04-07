#!/usr/bin/env python

import sys
import matplotlib.pyplot as plt

file = sys.argv[1]
with open(file) as f:
    jar = f.readlines()

jar = jar[464:]

x = []
y = []

for line in jar:
    tmp = line.split()
    x.append(float(tmp[1]))
    y.append(float(tmp[3]))

plt.plot(x, y, marker='o')
plt.show()
