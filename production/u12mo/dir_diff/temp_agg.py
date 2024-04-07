#!/usr/bin/env python

import sys
from statistics import mean, stdev

def extract(readFile, writeFile):
    with open(readFile, 'r') as f:
        jar = f.readlines()
    temp = int(readFile[readFile.find('at')+2:])

    dxu = []; dzu = []; dxmo = []; dzmo = []
    for line in jar:
        tmp = line.split()
        dxu.append(float(tmp[0]))
        dzu.append(float(tmp[1]))
        dxmo.append(float(tmp[2]))
        dzmo.append(float(tmp[3]))

    dxu_mean, dxu_dev = mean(dxu), stdev(dxu)
    dzu_mean, dzu_dev = mean(dzu), stdev(dzu)
    dxmo_mean, dxmo_dev = mean(dxmo), stdev(dxmo)
    dzmo_mean, dzmo_dev = mean(dzmo), stdev(dzmo)

    with open(writeFile, 'a') as f:
        f.write(f'{temp} {dxu_mean:e} {dzu_mean:e} ' +
            f'{dxmo_mean:e} {dzmo_mean:e} ' +
            f'{dxu_dev:e} {dzu_dev:e} {dxmo_dev:e} {dzmo_dev:e}\n')

def main():
    # input "./dir_diff" files
    files = sys.argv[1:]
    print(files)

    file1 = files[0]
    fileName = file1[file1.find('.')+1:file1.find('at')]
    writeFile = f'diffusivities.{fileName}'

    with open(writeFile, 'a') as f:
        f.write(f'# Diffusivities for {fileName}\n' +
                '# temp Dx_u Dz_u Dx_mo Dz_mo ' +
                'dev_dxu dev_dzu dev_dxmo dev_dzmo\n')

    for file in files:
        extract(file, writeFile)

if __name__ == '__main__':
    main()
