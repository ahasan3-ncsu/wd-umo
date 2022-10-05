#!/usr/bin/env python3

import sys
import matplotlib.pyplot as plt

def draw(fileName):
    with open(fileName, 'r') as f:
        jar = f.readlines()
    jar = jar[6:]

    step = []
    x = []; y = []; z = []
    for i in jar:
        x.append(float(i.split()[6]))
        y.append(float(i.split()[7]))
        z.append(float(i.split()[8]))

    tag = fileName[fileName.find('.')+1:]
    plt.plot(x, label='x')
    plt.plot(y, label='y')
    plt.plot(z, label='z')

    plt.legend()
    plt.show()

if __name__ == "__main__":
    folder = sys.argv[1:]
    print(folder)
    for file in folder:
        draw(file)
