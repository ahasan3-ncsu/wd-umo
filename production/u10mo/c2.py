#!/usr/bin/env python

import sys
import numpy as np
import matplotlib.pyplot as plt

def main():
    files = sys.argv[1:]

    if '-p' in files:
        files.remove('-p')
        p = 1
    else:
        p = 0

    print(files)
    for file in files:
        extract(file, p)

def extract(file, p):
    with open(file, 'r') as f:
        jar = f.readlines()

    #N_u = int(jar[1].split()[3])
    #print(N_u)

    x2_u = []; z2_u = []
    x2_mo = []; z2_mo = []

    for line in jar[2:]:
        tmp = line.split()
        x2_u.append(float(tmp[1]))
        z2_u.append(float(tmp[3]))
        x2_mo.append(float(tmp[4]))
        z2_mo.append(float(tmp[6]))

    step = list(range(len(x2_u)))

    m1, b1 = np.polyfit(step, x2_u, 1)
    m2, b2 = np.polyfit(step, z2_u, 1)
    m3, b3 = np.polyfit(step, x2_mo, 1)
    m4, b4 = np.polyfit(step, z2_mo, 1)

    if p:
        ordinate1 = [m1*x+b1 for x in step]
        ordinate2 = [m2*x+b2 for x in step]
        ordinate3 = [m3*x+b3 for x in step]
        ordinate4 = [m4*x+b4 for x in step]

        plt.plot(step, x2_u, 'r--', label='X_U')
        plt.plot(step, ordinate1, 'r')
        plt.plot(step, z2_u, 'g--', label='Z_U')
        plt.plot(step, ordinate2, 'g')
        plt.plot(step, x2_mo, 'b--', label='X_Mo')
        plt.plot(step, ordinate3, 'b')
        plt.plot(step, z2_mo, 'k--', label='Z_Mo')
        plt.plot(step, ordinate4, 'k')
        plt.legend()
        plt.show()

if __name__ == '__main__':
    main()
