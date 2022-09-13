#!/usr/bin/env python

import sys

def convert(fileName):
    with open(fileName, 'r') as f:
        jar = f.readlines()

    x = []; y = []
    for line in jar[2:]:
        tmp = line.split()
        x.append(float(tmp[0]))
        y.append(float(tmp[1]))

    k = 8.617333262e-05
    x = [1/k/i for i in x]
    #x = [1e4/i for i in x]

    writeFile = 'conv_' + fileName
    with open(writeFile, 'a') as f:
        f.write(jar[0] + jar[1])
        for i, j in zip(x, y):
            f.write(str(i) + ' ' + str(j) + '\n')

def main():
    files = sys.argv[1:]
    for file in files:
        convert(file)

if __name__ == '__main__':
    main()
