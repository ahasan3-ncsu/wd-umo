#!/usr/bin/env python3

import sys
import statistics
import numpy as np
import matplotlib.pyplot as plt

def draw(fileName, vv, slopes):
    with open(fileName, 'r') as f:
        jar = f.readlines()
    jar = jar[11:]

    step = []
    bar = []

    for x in jar:
        step.append(float(x.split()[0]))
        bar.append(float(x.split()[vv]))

    m, b = np.polyfit(step, bar, 1)
    print(m, '\t', b)
    slopes.append(m)

    ordinate = [m*x+b for x in step]

    tag = str(vv) + fileName[fileName.find('.')+1:]
    plt.plot(step, ordinate, label=tag)

def stat(slopeJar):
    print("Mean: ", statistics.mean(slopeJar))
    print("Stdev: ", statistics.stdev(slopeJar))

if __name__ == "__main__":
    folder = sys.argv[1:]
    print(folder)
    for v in [8, 9, 10]:
        print(f'Running for {v}')
        slopeJar = []
        for file in folder:
            draw(file, v, slopeJar)

        stat(slopeJar)

    plt.legend()
    plt.show()
