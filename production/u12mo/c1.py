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

    pN_u = int(jar[1].split()[3])

    x2_u = []; z2_u = []
    x2_mo = []; z2_mo = []

    for line in jar[5:]:
        tmp = line.split()
        x2_u.append(float(tmp[0]) * pN_u)
        z2_u.append(float(tmp[2]) * pN_u)
        x2_mo.append(float(tmp[3]) * pN_u)
        z2_mo.append(float(tmp[5]) * pN_u)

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

    tilt, temp = findNumb(file)

    gbdef_file = f'../../gb_definition/gb_sym_{tilt}.txt'
    with open(gbdef_file, 'r') as f:
        jar2 = f.readlines()

    for line in jar2:
        if str(temp) in line:
            tmp = line.split()
            nu = int(tmp[1])
            nmo = int(tmp[2])
            gbw = float(tmp[3])
            break

    cnmo = int(25/22 * nmo)
    cnu = nu + nmo - cnmo

    # 50,000 timesteps with a size of 0.002 ps
    to_pico = 1 / (50000 * 0.002)
    # 1e-20/1e-12; from angstrom^2/ps to m^2/s
    to_si = 1e-8

    Dx_u = m1 / (2*cnu) / 2 * to_pico * to_si
    Dz_u = m2 / (2*cnu) / 2 * to_pico * to_si
    Dx_mo = m3 / (2*cnmo) / 2 * to_pico * to_si
    Dz_mo = m4 / (2*cnmo) / 2 * to_pico * to_si

    writeFile = f'dir_diff.{tilt}at{temp}'
    with open(writeFile, 'a') as f:
        f.write(f'{Dx_u} {Dz_u} {Dx_mo} {Dz_mo}\n')

if __name__ == '__main__':
    main()
