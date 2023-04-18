#!/usr/bin/env python

import sys
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['text.usetex'] = True

def main():
    # input "res.txt" file
    file = sys.argv[1]
    with open(file, 'r') as f:
        jar = f.readlines()

    tilt = []; y_gbe = []; e_gbe = []; b_gbe = []
    for line in jar[1:]:
        tmp = line.split(',')
        tilt.append(float(tmp[0]))
        y_gbe.append(float(tmp[1]))
        e_gbe.append(float(tmp[2]))
        b_gbe.append(float(tmp[3]))

    # compute misorientation angles
    mang = []
    for t in tilt:
        p = t// 100
        q = (t% 100) // 10
        mang.append(360 * np.arctan(p/q) / np.pi)

    for gbe in [y_gbe, e_gbe, b_gbe]:
        gbe = [x for _, x in sorted(zip(mang, gbe))]
    mang = sorted(mang)

    plt.figure(figsize=(5,4))
    plt.errorbar(mang, y_gbe, e_gbe, color=plt.cm.jet(0.2), fmt='o',
            elinewidth=1, capsize=5, capthick=1, label='This Work')

    csl = [r'$\Sigma$41(190)', r'$\Sigma$13(150)', r'$\Sigma$5(130)',
            r'$\Sigma$5(120)', r'$\Sigma$17(350)', r'$\Sigma$25(340)']
    for i, txt in enumerate(csl):
        plt.annotate(txt, (mang[i]-2, 0.8), rotation=45)

    plt.scatter(mang, b_gbe, color=plt.cm.jet(0.8),
                marker='v', s=50, label='Beeler')

    mang2 = [0, *mang, 90]
    gbe2 = [0, *y_gbe, 0]
    plt.plot(mang2, gbe2)

    plt.xlim(0, 90)
    plt.ylim(0, 0.8)
    plt.xlabel('Misorientation angle (deg)')
    plt.ylabel(r'Grain boundary energy (Jm$^{-2}$)')
    plt.legend()
    plt.tight_layout()
    plt.savefig('gbe.pdf')
    plt.show()

if __name__ == '__main__':
    main()
