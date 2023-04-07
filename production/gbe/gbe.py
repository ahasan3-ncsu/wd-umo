#!/usr/bin/env python

import sys
from statistics import mean, stdev

def extract(relFile):
    with open(relFile, 'r') as f:
        jar = f.readlines()

    # taking E values after 100 ps to avoid segregation
    tmp = jar[3].split()
    pe = float(tmp[2])
    lx, lz = float(tmp[5]), float(tmp[7])
    na = float(tmp[8]) + float(tmp[9])

    return pe/na, lx*lz, na

def main():
    # input "relax" files
    files = sys.argv[1:]

    atomPE = []; ifA = []; nA = []
    for file in files:
        ape, area, numb = extract(file)
        atomPE.append(ape)
        ifA.append(area)
        nA.append(numb)

    #print(mean(atomPE))
    # hardcoded value, but it can retrieved
    # using this script with slight modification
    e0 = -4.556548816568047 # 1200 K
    gbe = []
    for e, ar, nu in zip(atomPE, ifA, nA):
        gbe.append((e - e0) * nu/2/ar * 16)

    #print(gbe)
    print(mean(gbe), stdev(gbe))

if __name__ == '__main__':
    main()
