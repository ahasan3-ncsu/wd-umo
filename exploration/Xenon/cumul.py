#!/usr/bin/env python3

import sys
import numpy as np
import matplotlib.pyplot as plt

num = 200
foo = [0]*num

files = sys.argv[1:]
for file in files:
    with open(file, 'r') as f:
        jar = f.readlines()
    jar = jar[2:]

    for i in range(num):
        foo[i] += float(jar[i].split()[10])

l = len(files)
foo = [x/l for x in foo]
plt.plot(foo)

m, b = np.polyfit(list(range(num)), foo, 1)
print(m)
ordinates = [m*x+b for x in list(range(num))]
plt.plot(ordinates)

plt.show()
