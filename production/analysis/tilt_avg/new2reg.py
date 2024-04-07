#!/usr/bin/env python3

import sys
import itertools
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def draw(file, mark, colo, lstyle, flag):
    with open(file, 'r') as f:
        jar = f.readlines()
    jar = jar[2:]

    x = []
    # misnomer alert
    y = []
    for line in jar:
        tmp = line.split()
        x.append(float(tmp[0]))
        y.append(float(tmp[2]))
        #y.append(float(tmp[4]))

    overT = [1e4/T for T in x]
    logD = [np.log(D) for D in y]

    p = -4
    m1, b1 = np.polyfit(overT[p:], logD[p:], 1)
    fit1 = [m1*x+b1 for x in overT[p:]]

    q = 3
    m2, b2 = np.polyfit(overT[:q], logD[:q], 1)
    fit2 = [m2*x+b2 for x in overT[:q]]

    colo1 = next(colo)
    tint1 = plt.cm.jet(1-colo1); tint2 = plt.cm.jet(colo1)
    lstyle1 = next(lstyle); lstyle2 = next(lstyle)
    mark1 = next(mark); mark2 = next(mark)

    plt.plot(overT[p:], np.exp(fit1), ls=lstyle1, color=tint1)
    plt.plot(overT[:q], np.exp(fit2), ls=lstyle1, color=tint1)
    plt.scatter(overT, y, marker=mark1, color=tint1)

    tag = next(flag)
    plt.plot([], [], color=tint1, marker=mark1, ls=lstyle1, label=tag)

def main():
    markers = itertools.cycle(('o','v','s','p','x','+'))
    tints = itertools.cycle((0.2,0.8,0.5,0.6,0.0,1.0))
    #tints = itertools.cycle(('#0c7fd0', '#0cd04a', '#c8d00c', '#d0420c', '#d00c8d', '#052d2a'))
    lines = itertools.cycle(('-', '--', '-.', ':', (0, (5, 10)), (0, (3, 1, 1, 10))))
    tags = itertools.cycle((
        r'$\gamma$U-7Mo',
        r'$\gamma$U-10Mo',
        r'$\gamma$U-12Mo'))

    plt.figure(figsize=(5,4))
    # input "new_diff" files
    files = sys.argv[1:]
    for file in files:
        draw(file, markers, tints, lines, tags)

    plt.ylim(1e-14, 1e-10)
    plt.xlabel(r'$10^4$/T (1/K)')
    plt.ylabel(r'$\overline{D}^{U}_{\parallel}$ (m$^2$s$^{-1}$)')
    #plt.ylabel(r'$\overline{D}^{Mo}_{\parallel}$ (m$^2$s$^{-1}$)')
    plt.yscale('log')
    plt.legend()
    plt.tight_layout()
    #plt.savefig(f"{files[0].split('/')[0]}_lin.pdf")
    #plt.savefig(f"asym_twist.pdf")
    plt.savefig(f"temporary.pdf")
    #plt.show()

if __name__ == '__main__':
    main()
