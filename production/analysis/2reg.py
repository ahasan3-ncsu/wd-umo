#!/usr/bin/env python3

import sys
import itertools
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def draw(file, mark, colo, lstyle):
    with open(file, 'r') as f:
        jar = f.readlines()
    jar = jar[2:]

    fileName = file[file.find('s.')+2:]

    x = []
    y_tot = []; e_tot = []
    for line in jar:
        tmp = line.split()
        x.append(float(tmp[0]))
        y_tot.append(float(tmp[5]))
        e_tot.append(float(tmp[6]))

    overT = [1e4/T for T in x]
    logD_tot = [np.log(D) for D in y_tot]

    p = -3
    m1, b1 = np.polyfit(overT[p:], logD_tot[p:], 1)
    tot_fit1 = [m1*x+b1 for x in overT[p:]]

    q = 3
    m2, b2 = np.polyfit(overT[:q], logD_tot[:q], 1)
    tot_fit2 = [m2*x+b2 for x in overT[:q]]

    colo1 = next(colo)
    tint1 = plt.cm.jet(1-colo1); tint2 = plt.cm.jet(colo1)
    lstyle1 = next(lstyle); lstyle2 = next(lstyle)
    mark1 = next(mark); mark2 = next(mark)

    plt.plot(overT[p:], np.exp(tot_fit1), ls=lstyle1, color=tint1)
    plt.plot(overT[:q], np.exp(tot_fit2), ls=lstyle1, color=tint1)
    plt.scatter(overT, y_tot, marker=mark1, color=tint1)
    #plt.errorbar(overT, y_tot, e_tot, color=tint, ls='None', capsize=3)
    #plt.plot([], [], color=tint, marker=next(mark), ls=next(lstyle),
    #        label=f'{{{fileName[-3:]}}}')
    #tag = f"{fileName.split('_')[0]} {{{fileName.split('_')[1]}}}"
    #tag = f"{{{fileName.split('_')[1]}}}"
    tag = f"u10mo {{{file[-3:]}}}"
    plt.plot([], [], color=tint1, marker=mark1, ls=lstyle1, label=tag)

def main():
    markers = itertools.cycle(('o','s','p','v','x','+'))
    tints = itertools.cycle((0.2,0.8,0.4,0.6,0.0,1.0))
    #tints = itertools.cycle(('#0c7fd0', '#0cd04a', '#c8d00c', '#d0420c', '#d00c8d', '#052d2a'))
    lines = itertools.cycle(('-', '--', ':', '-.', (0, (5, 10)), (0, (3, 1, 1, 10))))

    plt.figure(figsize=(5,4))
    # input "diffusivities" files
    files = sys.argv[1:]
    for file in files:
        draw(file, markers, tints, lines)

    plt.ylim(1e-13, 1e-10)
    plt.xlabel(r'$10^4$/T (1/K)')
    plt.ylabel(r'Diffusivity (m$^2$s$^{-1}$)')
    plt.yscale('log')
    plt.legend()
    plt.tight_layout()
    #plt.savefig(f"{files[0].split('/')[0]}_lin.pdf")
    plt.savefig(f"2reg.pdf")
    plt.show()

if __name__ == '__main__':
    main()
