#!/usr/bin/env python3

import sys
import itertools
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def func(x, a, d, k):
    return a + 1/d * np.log(1 - d*k*(x-1/1200))

def draw(file, mark, colo, lstyle):
    with open(file, 'r') as f:
        jar = f.readlines()
    jar = jar[2:]

    fileName = file[file.find('s.')+2:]

    x = []
    # misnomer alert
    y_u = []; e_u = []
    y_mo = []; e_mo = []
    for line in jar:
        tmp = line.split()
        x.append(float(tmp[0]))
        y_u.append(float(tmp[5]))
        e_u.append(float(tmp[6]))
        y_mo.append(float(tmp[3]))
        e_mo.append(float(tmp[4]))

    overT = [1/T for T in x]
    logD_u = [np.log(D) for D in y_u]
    logD_mo = [np.log(D) for D in y_mo]

    m1, b1 = np.polyfit(overT[-3:], logD_u[-3:], 1)
    m2, b2 = np.polyfit(overT[-3:], logD_mo[-3:], 1)
    p1, c1 = curve_fit(func, overT, logD_u,
            bounds=((-100, -5, -1*m1-1), (100, 0, -1*m1+1)))
    p2, c2 = curve_fit(func, overT, logD_mo,
            bounds=((-100, -5, -1*m2-1), (100, 0, -1*m2+1)))
    u_fit = [func(x, *p1) for x in overT]
    mo_fit = [func(x, *p2) for x in overT]
    m3, b3 = np.polyfit(overT, logD_u, 1)
    m4, b4 = np.polyfit(overT, logD_mo, 1)
    #u_fit = [m3*x+b3 for x in overT]
    #mo_fit = [m4*x+b4 for x in overT]

    colo1 = next(colo)
    tint1 = plt.cm.jet(1-colo1); tint2 = plt.cm.jet(colo1)
    lstyle1 = next(lstyle); lstyle2 = next(lstyle)
    mark1 = next(mark); mark2 = next(mark)

    plt.plot(overT, np.exp(u_fit), ls=lstyle1, color=tint1)
    #plt.plot(overT, np.exp(mo_fit), ls=lstyle2, color=tint2)
    plt.scatter(overT, y_u, marker=mark1, color=tint1)
    #plt.scatter(overT, y_mo, marker=mark2, color=tint2)
    #plt.errorbar(overT, y_u, e_u, color=tint, ls='None', capsize=3)
    #plt.errorbar(overT, y_mo, e_mo, c='g', ls='none', label='Mo')
    #plt.plot([], [], color=tint, marker=next(mark), ls=next(lstyle),
    #        label=f'{{{fileName[-3:]}}}')
    #tag = f"{fileName.split('_')[0]} {{{fileName.split('_')[1]}}}"
    #tag = f"{{{fileName.split('_')[1]}}}"
    tag = f"{file.split('/')[0]}"
    plt.plot([], [], color=tint1, marker=mark1, ls=lstyle1, label=tag)
    #plt.plot([], [], color=tint2, marker=mark2, ls=lstyle2, label='Mo '+tag)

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
    plt.xlabel('1/T (1/K)')
    plt.ylabel(r'Diffusivity (m$^2$s$^{-1}$)')
    plt.yscale('log')
    plt.legend()
    plt.tight_layout()
    #plt.savefig(f"{files[0].split('/')[0]}_lin.pdf")
    #plt.savefig(f"asym_twist.pdf")
    #plt.savefig(f"composition_sub.pdf")
    plt.show()

if __name__ == '__main__':
    main()
