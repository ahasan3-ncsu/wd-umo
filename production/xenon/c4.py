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

def findNumb(file):
    first_dot = file.find('.')
    start_dash = file.find('_', first_dot)
    last_dash = file.rfind('_')
    useful = file[start_dash+1:last_dash]
    tilt = int(useful[:useful.find('at')])
    temp = int(useful[useful.find('at')+2:])
    return tilt, temp

def extract(file, p):
    with open(file, 'r') as f:
        jar = f.readlines()

    x2_xe = []; z2_xe = []

    for line in jar[5:]:
        tmp = line.split()
        x2_xe.append(float(tmp[0]))
        z2_xe.append(float(tmp[2]))

    step = list(range(len(x2_xe)))

    m1, b1 = np.polyfit(step, x2_xe, 1)
    m2, b2 = np.polyfit(step, z2_xe, 1)

    if p:
        ordinate1 = [m1*x+b1 for x in step]
        ordinate2 = [m2*x+b2 for x in step]

        plt.plot(step, x2_xe, 'r--', label='X_Xe')
        plt.plot(step, ordinate1, 'r')
        plt.plot(step, z2_xe, 'g--', label='Z_Xe')
        plt.plot(step, ordinate2, 'g')
        plt.legend()
        plt.show()

    tilt, temp = findNumb(file)

    # 50,000 timesteps with a size of 0.002 ps
    to_pico = 1 / (50000 * 0.002)
    # 1e-20/1e-12; from angstrom^2/ps to m^2/s
    to_si = 1e-8

    Dx_xe = m1 / 2 * to_pico * to_si
    Dz_xe = m2 / 2 * to_pico * to_si

    writeFile = f'dir_diff.{tilt}at{temp}'
    with open(writeFile, 'a') as f:
        f.write(f'{Dx_xe} {Dz_xe}\n')

if __name__ == '__main__':
    main()
