#!/usr/bin/env python

import sys
import itertools
import numpy as np
import matplotlib.pyplot as plt

def draw(file, colus, flags, mark, colo, lstyle):
    with open(file, 'r') as f:
        jar = f.readlines()
    jar = jar[2:]

    x = []; y = []; e = []
    colu1 = next(colus)
    for line in jar:
        tmp = line.split()
        x.append(float(tmp[colu1[0]]))
        y.append(float(tmp[colu1[1]]))
        if len(colu1) == 3:
            e.append(float(tmp[colu1[2]]))

    overT = [1e4/T for T in x]
    logD = [np.log(D) for D in y]

    m, b = np.polyfit(overT, logD, 1)
    y_fit = [m*x+b for x in overT]

    colo1 = next(colo)
    tint1 = plt.cm.jet(colo1)
    lstyle1 = next(lstyle)
    mark1 = next(mark)
    tag = next(flags)

    plt.plot(overT, np.exp(y_fit), ls=lstyle1, color=tint1)
    if len(colu1) == 3:
        plt.errorbar(overT, y, e,
                     marker=mark1, color=tint1, ls='none', capsize=3)
        plt.errorbar([12], [1e-6], [1e-7],
                     color=tint1, marker=mark1, ls=lstyle1,
                     capsize=3, label=tag)
    else:
        plt.scatter(overT, y, marker=mark1, color=tint1)
        plt.errorbar([], [], [], elinewidth=0,
                     color=tint1, marker=mark1, ls=lstyle1, label=tag)

def main():
    # input files where x and y are in columns
    files = sys.argv[1:]

    n = len(files)
    if n > 1:
        tints = itertools.cycle(tuple([i/(n-1) for i in range(n)]))
    else:
        tints = itertools.cycle((0.3, 0.7))
    #markers = itertools.cycle(('o','s','p','v','x','+','^'))
    markers = itertools.cycle(('o','o','s','s','^','^','^'))
    lines = itertools.cycle(('-', '--', ':', '-.',
        (0, (5, 10)), (0, (3, 1, 1, 10))))

    # hardcoded
    columns = itertools.cycle(([0,1,4], [0,1],
        [0,2,5], [0,1], [0,3,6], [0,1]))
    tags = itertools.cycle((
        r'$\overline{D}^U_{\parallel}$',
        r'$D^U_{self}$ (S)',
        r'$\overline{D}^{Mo}_{\parallel}$',
        r'$D^{Mo}_{self}$ (S)',
        r'$\overline{D}^{Xe}_{\parallel}$',
        r'$D^{Xe}_{intr}$ (P)'))

    plt.figure(figsize=(5,6))
    for file in files:
        draw(file, columns, tags, markers, tints, lines)

    # change the y axis range
    plt.ylim(1e-28, 1e-10)
    plt.xlabel(r'$10^4$/T (1/K)')
    plt.ylabel(r'Diffusivity (m$^2$s$^{-1}$)')
    plt.yscale('log')
    plt.legend(loc='center right')
    plt.tight_layout()
    # change the output name in the next line
    plt.savefig('temporary.pdf')
    #plt.show()

if __name__ == '__main__':
    main()
