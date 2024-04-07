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
    # misnomer alert
    ratio = []
    for line in jar:
        tmp = line.split()
        x.append(float(tmp[0]))
        #ratio.append(float(tmp[2]) / float(tmp[1]))
        ratio.append(float(tmp[4]) / float(tmp[3]))

    overT = [1e4/T for T in x]

    colo1 = next(colo)
    tint1 = plt.cm.jet(1-colo1); tint2 = plt.cm.jet(colo1)
    lstyle1 = next(lstyle); lstyle2 = next(lstyle)
    mark1 = next(mark); mark2 = next(mark)

    plt.plot(overT, ratio, marker=mark1, ls=lstyle1, color=tint1)
    plt.hlines(1, 1e4/1200, 1e4/600, color='k', lw=0.5)
    #plt.plot(overT, np.exp(mo_fit), ls=lstyle2, color=tint2)
    #plt.scatter(overT, y_u, marker=mark1, color=tint1)
    #plt.scatter(overT, y_mo, marker=mark2, color=tint2)
    #plt.errorbar(overT, y_u, e_u, color=tint, ls='None', capsize=3)
    #plt.errorbar(overT, y_mo, e_mo, c='g', ls='none', label='Mo')
    #plt.plot([], [], color=tint, marker=next(mark), ls=next(lstyle),
    #        label=f'{{{fileName[-3:]}}}')
    #tag = f"{fileName.split('_')[0]} {{{fileName.split('_')[1]}}}"
    #tag = f"{{{fileName.split('_')[1]}}}"
    tag = f"{file.split('.')[1]}"
    plt.plot([], [], color=tint1, marker=mark1, ls=lstyle1, label=f'{{{tag}}}')
    #plt.plot([], [], color=tint2, marker=mark2, ls=lstyle2, label='Mo '+tag)

def main():
    markers = itertools.cycle(('o','s','p','v','x','+'))
    tints = itertools.cycle((0.2,0.8,0.4,0.6,0.0,1.0))
    #tints = itertools.cycle(('#0c7fd0', '#0cd04a', '#c8d00c', '#d0420c', '#d00c8d', '#052d2a'))
    lines = itertools.cycle(('-', '--', ':', '-.', (0, (5, 10)), (0, (3, 1, 1, 10))))

    plt.figure(figsize=(5,4))
    # input "new_diff" files
    files = sys.argv[1:]
    for file in files:
        draw(file, markers, tints, lines)

    #plt.ylim(1e-14, 1e-10)
    plt.xlabel(r'$10^4$/T (1/K)')
    #plt.ylabel(r'$D^{U}_{\parallel}$ / $D^{U}_{\perp}$')
    plt.ylabel(r'$D^{Mo}_{\parallel}$ / $D^{Mo}_{\perp}$')
    #plt.ylabel(r'$D^{Xe}_{\parallel}$ / $D^{Xe}_{\perp}$')
    #plt.yscale('log')
    plt.legend()
    plt.tight_layout()
    #plt.savefig(f"{files[0].split('/')[0]}_lin.pdf")
    #plt.savefig(f"asym_twist.pdf")
    plt.savefig(f"ratio_para_perp.pdf")
    #plt.show()

if __name__ == '__main__':
    main()
