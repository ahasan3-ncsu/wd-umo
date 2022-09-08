#!/usr/bin/env python3

import sys
import matplotlib.pyplot as plt

def main():
    files = sys.argv[1:]
    print(files)

    diffs = []

    for file in files:
        with open(file, 'r') as f:
            jar = f.readlines()

        jar = [float(x) for x in jar]
        foo = []
        bar = []
        for x in jar:
            if x > 9:
                foo.append(x)
            else:
                bar.append(x)

        diffs.append(sum(foo)/len(foo))

    print(diffs)
    diffs = [x/40*1e-11 for x in diffs]
    temps = list(range(600, 1300, 200))
    temps = [1/x for x in temps]

    plt.plot(temps, diffs)
    plt.yscale('log')
    plt.show()

if __name__ == '__main__':
    main()
