#!/usr/bin/env python

import sys
from statistics import mean, stdev

def extract(relFile):
    with open(relFile, 'r') as f:
        jar = f.readlines()

    tmp = jar[-1].split()
    lx, lz = float(tmp[5]), float(tmp[7])
    na = float(tmp[8]) + float(tmp[9])

    msdFile = relFile.replace('relax', 'msd')
    with open(msdFile, 'r') as f:
        foo = f.readlines()
    tra = foo[-20:]

    eSum = 0
    for line in tra:
        eSum += float(line.split()[2])
    pe = eSum/len(tra)

    return pe/na, lx*lz, na

def main():
    # input "relax" files
    # it also replaces 'relax' with 'msd'
    files = sys.argv[1:]

    atomPE = []; ifA = []; nA = []
    for file in files:
        ape, area, numb = extract(file)
        atomPE.append(ape)
        ifA.append(area)
        nA.append(numb)

    # hardcoded value, but it can retrieved
    # using this script with slight modification
    #e0 = -4.6369915771484 # 600 K
    e0 = -4.5565576171875 # 1200 K
    gbe = []
    for e, ar, nu in zip(atomPE, ifA, nA):
        gbe.append((e - e0) * nu/2/ar * 16)

    print(gbe)
    print(mean(gbe), stdev(gbe))

if __name__ == '__main__':
    main()
