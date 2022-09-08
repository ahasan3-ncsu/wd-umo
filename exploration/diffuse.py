#!/usr/bin/env python3

import math
import numpy as np
from matplotlib import cm
import matplotlib.pyplot as plt

temp = [600, 800, 1000, 1200]
temp = [1/x for x in temp]

a120 = [2.375e-8, 1.073e-7, 8.768e-7, 3.930e-6, '{120}']
a310 = [2.056e-8, 6.007e-8, 3.849e-7, 3.143e-6, '{130}']
a150 = [1.311e-8, 9.569e-8, 4.128e-7, 2.064e-6, '{150}']
a190 = [7.269e-9, 4.636e-8, 1.804e-7, 8.731e-7, '{190}']
a430 = [4.972e-9, 3.064e-8, 1.151e-7, 8.632e-7, '{340}']
a350 = [1.804e-8, 1.601e-7, 5.871e-7, 2.785e-6, '{350}']

k = 3.9e6 / 7.8 * 225 / 16 * 1e-12

colors = cm.inferno(np.linspace(0, 1, 6))
for c, i in zip(colors, [a120, a430, a150, a190, a310, a350]):
    p = [k*x for x in i[:4]]
    j = [math.log(x) for x in p]
    m, b = np.polyfit(temp, j, 1)
    ordinates = [math.exp(m*x+b) for x in temp]
    plt.semilogy(temp, ordinates, label=i[4], color=c)
    plt.scatter(temp, p, color=c)

plt.legend()
plt.xlabel('1/T')
plt.ylabel('Diffusivity')
plt.show()
