#!/usr/bin/env python3

import math
import numpy as np
from matplotlib import cm
import matplotlib.pyplot as plt

temp = [600, 800, 1000, 1200]
temp = [1/x for x in temp]

a110 = [1.258795984990619e-08, 1.1732783583489674e-07, 8.538380206378985e-07, 4.902426998123827e-06, '{110}']
a130 = [1.330673864915571e-08, 8.1210378611632240e-08, 3.807585924953095e-07, 2.256638529080675e-06, '{130}']
a190 = [3.764530769230775e-09, 3.3519966604127576e-08, 1.924309786116322e-07, 6.294348442776734e-07, '{190}']
a350 = [2.664925816135083e-08, 1.4050235459662286e-07, 8.954983564727953e-07, 4.666461911819886e-06, '{350}']

k = 3.9e6 / 7.8 * 225 / 16 * 1e-12

colors = cm.inferno(np.linspace(0, 1, 4))
for c, i in zip(colors, [a110, a130, a190, a350]):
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
