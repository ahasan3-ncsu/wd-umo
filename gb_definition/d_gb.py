#!/usr/bin/env python3

import sys
import itertools
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def draw(file, mark, colo, lstyle):
    with open(file, 'r') as f:
        jar = f.readlines()
    jar = jar[4:]

    x = []; y = []
    for line in jar:
        tmp = line.split()
        x.append(float(tmp[0]))
        y.append(float(tmp[3]))

    m1, b1 = np.polyfit(x, y, 1)
    fit = [m1*x+b1 for x in x]

    colo1 = next(colo)
    tint1 = plt.cm.jet(1-colo1); tint2 = plt.cm.jet(colo1)
    lstyle1 = next(lstyle); lstyle2 = next(lstyle)
    mark1 = next(mark); mark2 = next(mark)

    plt.plot(x, y, ls=lstyle1, color=tint1)
    plt.scatter(x, y, marker=mark1, color=tint1)

    #tag = f"{{{file[file.rfind('_')+1:file.rfind('.')]}}}"
    tag = f"{file[file.find('_')+1:file.rfind('_')]} {{{file[file.rfind('_')+1:file.rfind('.')]}}}"
    plt.plot([], [], color=tint1, marker=mark1, ls=lstyle1, label=tag)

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

    plt.xlabel('T (K)')
    plt.ylabel(r'$\delta_{gb}$ ($\AA$)')
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"temporary.pdf")
    #plt.show()

if __name__ == '__main__':
    main()
