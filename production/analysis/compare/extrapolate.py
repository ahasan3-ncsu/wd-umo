#!/usr/bin/env python

import sys
import itertools
import numpy as np
import matplotlib.pyplot as plt

def compute(file):
    with open(file, 'r') as f:
        jar = f.readlines()
    jar = jar[2:]

    x = []; y = []
    for line in jar:
        tmp = line.split()
        x.append(float(tmp[0]))
        y.append(float(tmp[1]))

    overT = [1e4/T for T in x]
    logD = [np.log(D) for D in y]
    m, b = np.polyfit(overT, logD, 1)

    x_test = [1e4/T for T in [600, 800, 1000, 1200]]
    y_pred = [m*x+b for x in x_test]
    D_pred = [np.exp(i) for i in y_pred]
    print(D_pred)

def main():
    # input files where x and y are in columns
    files = sys.argv[1:]

    for file in files:
        compute(file)

if __name__ == '__main__':
    main()
