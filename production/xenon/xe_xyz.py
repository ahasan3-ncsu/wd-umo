#!/usr/bin/env python3

import sys

def main():
    # input "xe_pos" files
    files = sys.argv[1:]
    print(files)

    for file in files:
        extract(file)

def extract(file):
    with open(file, 'r') as f:
        jar = f.readlines()

    fileName = file[file.find('.')+1:]
    writeFile = f'buff_xyz.{fileName}'

    N = int(jar[3])
    chunk = N + 9
    timesteps = len(jar) // chunk

    start = 20
    buffDiff = 10
    buffLen = 50
    xe_x = [0.0]*buffLen; xe_y = [0.0]*buffLen; xe_z = [0.0]*buffLen

    for b in range(start, timesteps-buffLen, buffDiff):
        r_init = []
        for line in jar[b*chunk+9: (b+1)*chunk]:
            tmp = line.split()
            r_init.append([float(x) for x in tmp[2:]])

        for j in range(buffLen):
            for ii in range(N):
                r_curr = [float(x) for x in jar[(b+j+1)*chunk+9+ii].split()[2:]]

                x2 = (r_curr[0] - r_init[ii][0]) ** 2
                y2 = (r_curr[1] - r_init[ii][1]) ** 2
                z2 = (r_curr[2] - r_init[ii][2]) ** 2

                xe_x[j] += x2; xe_y[j] += y2; xe_z[j] += z2

    numBuff = (timesteps - buffLen - start) // buffDiff + 1
    xe_xpa = [x / N / numBuff for x in xe_x]
    xe_ypa = [x / N / numBuff for x in xe_y]
    xe_zpa = [x / N / numBuff for x in xe_z]

    with open(writeFile, 'a') as f:
        f.write(f'#Number of buffers: {numBuff}\n' +
                f'#Xe in gb: {N}\n#Xe in bulk: 0\n' +
                '#Buffer averaged directional MSDs in GB\n' +
                '#xe_x2 xe_y2 xe_z2\n0.0 0.0 0.0\n')
        for i in range(buffLen):
            f.write(f'{xe_xpa[i]:.5} {xe_ypa[i]:.5} {xe_zpa[i]:.5}\n')

if __name__ == '__main__':
    main()
