#!/usr/bin/env python

from scipy.stats import linregress

import sys
import itertools
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['text.usetex'] = True

def extract(file):
    with open(file, 'r') as f:
        jar = f.readlines()

    jar = jar[2]    # 600 K
    #jar = jar[8]    # 1200 K
    fileName = file[file.find('s.')+2:]
    return fileName, jar

def main():
    x = []
    y_u = []; e_u = []
    y_mo = []; e_mo = []
    y_xe = []; e_xe = []

    # input "umoxe_diff" files
    files = sys.argv[1:]
    for file in files:
        name, jar = extract(file)
        x.append(int(name[-3:]))

        tmp = jar.split()
        y_u.append(float(tmp[1]))
        y_mo.append(float(tmp[2]))
        y_xe.append(float(tmp[3]))
        e_u.append(float(tmp[4]))
        e_mo.append(float(tmp[5]))
        e_xe.append(float(tmp[6]))

    # compute misorientation angles
    tilt = []
    for i in x:
        p = i // 100
        q = (i % 100) // 10
        tilt.append(360 * np.arctan(p/q) / np.pi)

    y_u = [x for _, x in sorted(zip(tilt, y_u))]
    e_u = [x for _, x in sorted(zip(tilt, e_u))]
    y_mo = [x for _, x in sorted(zip(tilt, y_mo))]
    e_mo = [x for _, x in sorted(zip(tilt, e_mo))]
    y_xe = [x for _, x in sorted(zip(tilt, y_xe))]
    e_xe = [x for _, x in sorted(zip(tilt, e_xe))]
    tilt = sorted(tilt)

    tags = itertools.cycle((
        r'$D^U_{\parallel}$',
        r'$D^{Mo}_{\parallel}$',
        r'$D^{Xe}_{\parallel}$'))

    fig, ax1 = plt.subplots()
    fig.set_size_inches(5, 4)

    gbe = [0.53, 0.57, 0.55, 0.57]

    #gbe = [0.55, 0.70, 0.71, 0.70, 0.75, 0.66]
    #agbe = [0.77, 1.15, 0.41, 1.10, 0.84, 1.14]
    #a_u = [5.31e-11, 2.35e-11, 9.06e-12, 4.71e-11, 4.51e-11, 4.60e-11]
    #gbe = gbe + agbe
    #y_u = y_u + a_u

    slope, intercept, r_value, p_value, std_err = linregress(gbe, y_u[:4])
    #slope, intercept, r_value, p_value, std_err = linregress(gbe, y_u)
    print(r_value)

    ax1.scatter(gbe, y_u[:4], label='GB structure')

    m, b = np.polyfit(gbe, y_u[:4], 1)
    #m, b = np.polyfit(gbe, y_u, 1)
    pred = [m*x+b for x in gbe]
    #ax1.scatter(gbe, y_u, label='GB structure')
    ax1.plot(gbe, pred, color='g', label='Linear fit')

    csl = [r'sym \{190\}', r'sym \{150\}', r'sym \{130\}', r'sym \{120\}']
        #csl = [r'sym \{190\}', r'sym \{150\}', r'sym \{130\}',
        #       r'sym \{120\}', r'sym \{350\}', r'sym \{340\}']
        #       r'asym \{110\}', r'asym \{130\}', r'asym \{190\}',
        #       r'asym \{350\}', r'twist \{110\}', r'twist \{230\}']
    for i, txt in enumerate(csl):
        ax1.annotate(txt, (gbe[i]+0.002, y_u[i]+0.03e-13), rotation=25)
        #ax1.annotate(txt, (gbe[i]+0.001, y_u[i]+0.05e-11), rotation=35)

    ax1.set_xlim(0.5, 0.6)
    ax1.set_ylim(0, 3e-13)
    #ax1.set_xlim(0.3, 1.4)
    #ax1.set_ylim(0, 7e-11)
    ax1.set_xlabel('Grain boundary energy (Jm$^{-2}$)')
    ax1.set_ylabel(r'$D^U_{\parallel}$ (m$^2$s$^{-1}$)')
    plt.legend(loc='upper left')
    #plt.legend(loc='lower right')

    plt.tight_layout()
    plt.savefig('temporary.pdf')

if __name__ == '__main__':
    main()
