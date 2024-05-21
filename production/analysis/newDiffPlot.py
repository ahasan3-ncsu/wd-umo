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

    x = []; y = []; e = []
    for line in jar:
        tmp = line.split()
        x.append(float(tmp[0]))
        #y.append(float(tmp[1]))    # U perp
        #e.append(float(tmp[5]))    # U perp dev
        #y.append(float(tmp[2]))    # U parallel
        #e.append(float(tmp[6]))    # U parallel dev
        #y.append(float(tmp[3]))    # Mo perp
        #e.append(float(tmp[7]))    # Mo perp dev
        #y.append(float(tmp[4]))    # Mo parallel
        #e.append(float(tmp[8]))    # Mo parallel dev
        #y.append(float(tmp[1]))    # Xe perp
        #e.append(float(tmp[3]))    # Xe perp dev
        y.append(float(tmp[2]))    # Xe parallel
        e.append(float(tmp[4]))    # Xe parallel dev

    overT = [1e4/T for T in x]
    logD = [np.log(D) for D in y]

    m1, b1 = np.polyfit(overT, logD, 1)
    fit = [m1*x+b1 for x in overT]

    colo1 = next(colo)
    tint1 = plt.cm.jet(1-colo1)
    lstyle1 = next(lstyle)
    mark1 = next(mark)

    plt.plot(overT, np.exp(fit), ls=lstyle1, color=tint1)
    plt.errorbar(overT, y, e,
                 marker=mark1, color=tint1, ls='none', capsize=3)

    tag = f"{file[file.find('.')+1:file.rfind('_')]} {{{file.split('_')[-1]}}}"
    #tag = f"{{{file.split('.')[1]}}}"
    plt.errorbar([12], [1e-15], [1e-16],
                 color=tint1, marker=mark1, ls=lstyle1,
                 capsize=3, label=tag)

def main():
    markers = itertools.cycle(('o','s','D','v','<','>'))
    tints = itertools.cycle((0.2,0.8,0.4,0.6,0.0,1.0))
    lines = itertools.cycle(('-', '--', ':', '-.',
                             (0, (5, 10)), (0, (3, 1, 1, 10))))

    plt.figure(figsize=(5,4))
    # input "new_diff" files
    files = sys.argv[1:]
    for file in files:
        draw(file, markers, tints, lines)

    plt.ylim(1e-14, 1e-10)
    plt.xlabel(r'$10^4$/T (1/K)')
    #plt.ylabel(r'$D^{U}_{\perp}$ (m$^2$s$^{-1}$)')
    #plt.ylabel(r'$D^{U}_{\parallel}$ (m$^2$s$^{-1}$)')
    #plt.ylabel(r'$D^{Mo}_{\perp}$ (m$^2$s$^{-1}$)')
    #plt.ylabel(r'$D^{Mo}_{\parallel}$ (m$^2$s$^{-1}$)')
    #plt.ylabel(r'$D^{Xe}_{\perp}$ (m$^2$s$^{-1}$)')
    plt.ylabel(r'$D^{Xe}_{\parallel}$ (m$^2$s$^{-1}$)')
    plt.yscale('log')
    plt.legend()
    plt.tight_layout()
    #plt.savefig(f"{files[0].split('/')[0]}_lin.pdf")
    #plt.savefig(f"asym_twist.pdf")
    plt.savefig(f"temporary.pdf")
    #plt.show()

if __name__ == '__main__':
    main()
