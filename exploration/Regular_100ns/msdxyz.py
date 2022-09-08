#!/usr/bin/env python3

import sys
import matplotlib.pyplot as plt

def draw(fileName):
    with open(fileName, 'r') as f:
        jar = f.readlines()
    jar = jar[2:]

    step = []
    x = []; y = []; z = []
    for i in jar:
        step.append(float(i.split()[0]))
        x.append(float(i.split()[7]))
        y.append(float(i.split()[8]))
        z.append(float(i.split()[9]))

    tag = fileName[fileName.find('.')+1:]
    plt.plot(step, x, label='x', c='r')
    plt.plot(step, y, label='y', c='g')
    plt.plot(step, z, label='z', c='b')
    plt.ylim((0,100))

if __name__ == "__main__":
    folder = sys.argv[1:]
    print(folder)
    for file in folder:
        draw(file)

    plt.legend()
    plt.show()
