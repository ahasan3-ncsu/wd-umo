#!/usr/bin/env python3

import sys
import itertools
import numpy as np
import matplotlib.pyplot as plt

def draw(file):
    with open(file, 'r') as f:
        jar = f.readlines()
    jar = jar[2:]

    x = []
    y_u = []; e_u = []
    y_mo = []; e_mo = []
    y_xe = []; e_xe = []
    for line in jar:
        tmp = line.split()
        x.append(float(tmp[0]))
        y_u.append(float(tmp[1]))
        e_u.append(float(tmp[2]))
        y_mo.append(float(tmp[3]))
        e_mo.append(float(tmp[4]))
        y_xe.append(float(tmp[5]))
        e_xe.append(float(tmp[6]))

    overT = [1e4/T for T in x]
    logD_u = [np.log(D) for D in y_u]
    logD_mo = [np.log(D) for D in y_mo]
    logD_xe = [np.log(D) for D in y_xe]

    m1, b1 = np.polyfit(overT, logD_u, 1)
    u_fit = [m1*x+b1 for x in overT]
    m2, b2 = np.polyfit(overT, logD_mo, 1)
    mo_fit = [m2*x+b2 for x in overT]
    m3, b3 = np.polyfit(overT, logD_xe, 1)
    xe_fit = [m3*x+b3 for x in overT]

    #colo1 = next(colo)
    #tint1 = plt.cm.jet(colo1)
    #lstyle1 = next(lstyle)
    #mark1 = next(mark)
    #tag = f"{fileName.split('_')[0]} {{{fileName.split('_')[1]}}}"
    #tag = f"{fileName[fileName.find('/')+1:fileName.find('.')]}"

    #plt.plot(overT, np.exp(u_fit), ls=lstyle1, color=tint1)
    #plt.scatter(overT, y_tot, marker=mark1, color=tint1)
    #plt.plot([], [], color=tint1, marker=mark1, ls=lstyle1, label=tag)

    plt.plot(overT, np.exp(u_fit))
    plt.scatter(overT, y_u, label='U')
    plt.plot(overT, np.exp(mo_fit))
    plt.scatter(overT, y_mo, label='Mo')
    plt.plot(overT, np.exp(xe_fit))
    plt.scatter(overT, y_xe, label='Xe')

def main():
    # input "diffusivities" files of compositions
    files = sys.argv[1:]

    #n = len(files)
    #tints = itertools.cycle(tuple([i/(n-1) for i in range(n)]))
    #markers = itertools.cycle(('o','s','p','v','x','+'))
    #lines = itertools.cycle(('-', '--', ':', '-.', (0, (5, 10)), (0, (3, 1, 1, 10))))

    plt.figure(figsize=(5,4))
    for file in files:
        draw(file)

    #plt.ylim(1e-13, 1e-10)
    plt.xlabel(r'$10^4$/T (1/K)')
    plt.ylabel(r'Diffusivity (m$^2$s$^{-1}$)')
    plt.yscale('log')
    plt.legend()
    plt.tight_layout()
    #plt.savefig('composition.pdf')
    plt.show()

if __name__ == '__main__':
    main()
