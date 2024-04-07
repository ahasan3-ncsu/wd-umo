#!/usr/bin/env python

import sys
import numpy as np

def main():
    num_temp = 7
    num_var = 9
    foo = [[0 for j in range(num_var)] for i in range(num_temp)]

    files = sys.argv[1:]
    for file in files:
        with open(file, 'r') as f:
            jar = f.readlines()
        jar = jar[2:]

        for i in range(num_temp):
            tmp = jar[i].split()
            for j in range(num_var):
                if j in [0, 1, 2, 3, 4]:
                    foo[i][j] += float(tmp[j])
                else:
                    foo[i][j] += (float(tmp[j]))**2

    N = len(files)
    for i in range(num_temp):
        for j in range(num_var):
            foo[i][j] /= N
        for k in [5, 6, 7, 8]:
            foo[i][k] = np.sqrt(foo[i][k])

    # input "new_diff" files from ../
    writeFile = f"{files[0][:files[0].find('/')]}.avg"
    with open(writeFile, 'a') as f:
        f.write('# Tilt-averaged diffusivity\n' +
                '# temp Dx_u Dz_u Dx_mo Dz_mo ' +
                'dev_dxu dev_dzu dev_dxmo dev_dzmo\n')
        for i in range(num_temp):
            for j in range(num_var):
                f.write(f'{foo[i][j]:e} ')
            f.write('\n')

if __name__ == '__main__':
    main()
