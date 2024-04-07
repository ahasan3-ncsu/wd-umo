#!/usr/bin/env python

import sys
from statistics import mean, stdev

def extract(readFile, writeFile):
    with open(readFile, 'r') as f:
        jar = f.readlines()
    temp = int(readFile[readFile.find('at')+2:])

    dxXe = []; dzXe = []
    for line in jar:
        tmp = line.split()
        dxXe.append(float(tmp[0]))
        dzXe.append(float(tmp[1]))

    dxXe_mean, dxXe_dev = mean(dxXe), stdev(dxXe)
    dzXe_mean, dzXe_dev = mean(dzXe), stdev(dzXe)

    with open(writeFile, 'a') as f:
        f.write(f'{temp} {dxXe_mean:e} {dzXe_mean:e} ' +
            f'{dxXe_dev:e} {dzXe_dev:e}\n')

def main():
    # input "./dir_diff" files
    files = sys.argv[1:]
    print(files)

    file1 = files[0]
    fileName = file1[file1.find('.')+1:file1.find('at')]
    writeFile = f'diffusivities.{fileName}'

    with open(writeFile, 'a') as f:
        f.write(f'# Diffusivities for {fileName}\n' +
                '# temp Dx_xe Dz_xe dev_dxXe dev_dzXe\n')

    for file in files:
        extract(file, writeFile)

if __name__ == '__main__':
    main()
