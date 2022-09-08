#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

temps = list(range(600, 1300, 100))
diffs = [2.251e-13, 4.978e-13, 1.528e-12, 4.170e-12, 1.021e-11, 2.298e-11, 4.995e-11]

overT = [1/T for T in temps]
logD = [np.log(D) for D in diffs]

# Visulaize points
plt.scatter(overT, logD)
#plt.plot(overT, logD, 'r')

# Linear fit
m, b = np.polyfit(overT, logD, 1)
ordinates = [m*x + b for x in overT]
plt.plot(overT, ordinates, 'turquoise', label='Linear')

# Define the Sub-Arrhenius function
def func(x, a, d, k):
    return a + 1/d * np.log(1 - d*k*(x-1/1200))

# Fit through the highest points
m0, b0 = np.polyfit(overT[-2:], logD[-2:], 1)

# Fit using scipy
param, cov = curve_fit(func, overT, logD, bounds=((-100, -5, -1*m0-1), (100, 0, -1*m0+1)))
print(param)

yfit = [func(x, *param) for x in overT]
plt.plot(overT, yfit, label='Sub-Arrhenius')

plt.legend()
plt.xlabel('1/T')
plt.ylabel('ln(D)')
plt.show()
