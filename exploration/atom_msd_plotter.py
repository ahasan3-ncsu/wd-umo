#!/usr/bin/env python3

import matplotlib.pyplot as plt

with open('atom_msd.txt', 'r') as f:
    jar = f.readlines()

jar = [float(x) for x in jar]
step = list(range(len(jar)))

plt.scatter(step, jar)
plt.show()
