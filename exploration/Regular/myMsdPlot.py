#!/usr/bin/env python3

import sys
import matplotlib.pyplot as plt

files = sys.argv[1:]
print(files)

with open(files[0], 'r') as f:
    jar = f.readlines()
jar = jar[2:]

step = []
bar = []
for x in jar:
    step.append(float(x.split()[0]))
    bar.append(float(x.split()[9]))

plt.scatter(step, bar)
plt.plot(step, bar, label='LAMMPS MSD')

with open(files[1], 'r') as f:
    jar2 = f.readlines()

step2 = []
bar2 = []
for x in jar2:
    step2.append(float(x.split()[0]))
    bar2.append(float(x.split()[1]))

plt.plot(step2, bar2, label='My MSD')

plt.legend()
plt.show()
