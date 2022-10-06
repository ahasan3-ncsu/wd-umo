#!/usr/bin/env python

import sys
import numpy as np
import matplotlib.pyplot as plt

def draw(fileName, writeFile, p):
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

    m1, b1 = np.polyfit(step, x, 1)
    m2, b2 = np.polyfit(step, y, 1)
    m3, b3 = np.polyfit(step, z, 1)

    with open(writeFile, 'a') as f:
        f.write(f'{m1:e} {m2:e} {m3:e}\n')

    if p:
        ordinate1 = [m1*x+b1 for x in step]
        ordinate2 = [m2*x+b2 for x in step]
        ordinate3 = [m3*x+b3 for x in step]

        plt.plot(step, x, 'r--', label='X')
        plt.plot(step, ordinate1, 'r')
        plt.plot(step, y, 'g--', label='Y')
        plt.plot(step, ordinate2, 'g')
        plt.plot(step, z, 'b-.', label='Z')
        plt.plot(step, ordinate3, 'b')
        plt.legend()
        plt.show()

def main():
    # input "xyz_msd" files
    folder = sys.argv[1:]
    if '-p' in folder:
        folder.remove('-p')
        p = 1
    else:
        p = 0
    print(folder)

    file1 = folder[0]
    fileName = file1[file1.find('.')+1:-2]
    writeFile = f'xyz_slopes.{fileName}'

    with open(writeFile, 'a') as f:
        f.write('# Slopes for diffusing atom XYZ MSDs\n' +
                '# X Y Z\n')

    for file in folder:
        draw(file, writeFile, p)

if __name__ == "__main__":
    main()
