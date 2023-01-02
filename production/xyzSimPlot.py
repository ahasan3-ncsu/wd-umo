#!/usr/bin/env python

# Produces a simplified plot
# MSD is anchored at 0

import sys
import numpy as np
import matplotlib.pyplot as plt

def draw(fileName):
    with open(fileName, 'r') as f:
        jar = f.readlines()

    # get number of specific atoms from buff_xyz
    # the indices below are hardcoded
    jar = jar[5:]

    x = []; y = []; z = []
    for line in jar:
        tmp = line.split()
        x.append(float(tmp[6]))
        y.append(float(tmp[7]))
        z.append(float(tmp[8]))
    step = list(range(len(x)))
    time = [x/5 for x in step]

    m1, b1 = np.polyfit(step, x, 1)
    m2, b2 = np.polyfit(step, y, 1)
    m3, b3 = np.polyfit(step, z, 1)

    ordinate1 = [m1*x for x in step]
    ordinate2 = [m2*x for x in step]
    ordinate3 = [m3*x for x in step]

    plt.figure(figsize=(5,4))
    plt.plot(time, ordinate1, c='r', ls='-', label='x')
    plt.plot(time, ordinate2, c='g', ls='-.', label='y')
    plt.plot(time, ordinate3, c='b', ls='--', label='z')
    plt.xlabel('Time (ns)')
    plt.ylabel(r'MSD ($\AA^2$)')
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{fileName.split('_')[-2]}xyz.pdf")
    plt.show()

def main():
    # input "xyz_msd" files
    folder = sys.argv[1:]
    print(folder)

    for file in folder:
        draw(file)

if __name__ == "__main__":
    main()
