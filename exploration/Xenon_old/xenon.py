#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt

U = [3.31e-6, 1.45e-7]
Mo = [1.25e-6, 2.74e-7]
#Xe = [2.13e-5, 3.77e-5]
Xe = [2.66e-5, 4.13e-5]

x = ['U', 'Mo', 'Xe']
y = [3.31e-6, 1.25e-6, 2.13e-5]
y = [227/32 * x * 1e-6 for x in y]
e = [1.45e-7, 2.74e-7, 3.77e-7]
e = [227/32 * x * 1e-6 for x in e]

plt.scatter(x, y, s=2.0)
plt.errorbar(x, y, e, linestyle='None')
plt.show()
