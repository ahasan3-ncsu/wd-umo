#!/usr/bin/env python

import sys
import matplotlib.pyplot as plt
from statistics import mean

def draw(fileName):
    with open(fileName, 'r') as f:
        jar = f.readlines()
    jar = jar[2:]

    x = []; y = []; z = []
    for line in jar:
        tmp = line.split()
        x.append(float(tmp[0]))
        y.append(float(tmp[1]))
        z.append(float(tmp[2]))

    ords = []
    for ii in [x, y, z]:
        m = mean(ii)
        ords.append([m * jj for jj in range(50)])

    for kk, tt in zip(range(3), ['X', 'Y', 'Z']):
        plt.plot(ords[kk], label=tt)

    plt.legend()
    plt.show()

if __name__ == '__main__':
    files = sys.argv[1:]
    print(files)
    for file in files:
        draw(file)
