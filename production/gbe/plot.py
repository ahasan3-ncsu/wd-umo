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

    tilt = []; y_gbe = []; e_gbe = [];
    for line in jar[1:]:
        tmp = line.split(',')
        tilt.append(float(tmp[0]))
        y_gbe.append(float(tmp[1]))
        e_gbe.append(float(tmp[2]))

    # compute misorientation angles
    mang = []
    for t in tilt:
        p = t// 100
        q = (t% 100) // 10
        mang.append(360 * np.arctan(p/q) / np.pi)

    y_gbe = [x for _, x in sorted(zip(mang, y_gbe))]
    e_gbe = [x for _, x in sorted(zip(mang, e_gbe))]
    mang = sorted(mang)

    plt.figure(figsize=(5,4))
    plt.errorbar(mang, y_gbe, e_gbe, color=plt.cm.jet(0.2), marker='o', ls= '-',
            elinewidth=3, capsize=5, capthick=1, label='TW')

    #csl = [r'$\Sigma$41(190)', r'$\Sigma$13(150)', r'$\Sigma$5(130)',
    #        r'$\Sigma$5(120)', r'$\Sigma$17(350)', r'$\Sigma$25(340)']
    #for i, txt in enumerate(csl):
    #    plt.annotate(txt, (tilt[i]-2, 4.6e-12), rotation=45)

    #plt.xlim(0, 90)
    #plt.ylim(0, 4.6e-12)
    plt.xlabel('Misorientation angle (deg)')
    #plt.ylabel(r'Diffusivity (m$^2$s$^{-1}$)')
    plt.legend(loc='center right')
    plt.tight_layout()
    #plt.savefig('dvstilt.pdf')
    plt.show()

if __name__ == '__main__':
    main()
