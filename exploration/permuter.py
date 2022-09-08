#!/usr/bin/env python3

import os

tilts = [110, 130, 190, 350]
temp = [600, 800, 1000, 1200]

perm = [[x, y] for x in tilts for y in temp]

#for i in range(len(perm)):
#	os.system(f'asym_generator.py -a {perm[i][0]} -t {perm[i][1]} \
#			-i asym -o {perm[i][0]}at{perm[i][1]}_ -n 5')

for i in range(len(perm)):
	os.system(f'$HOME/builds/UMoly/scripts/msdLinReg.py {perm[i][0]}at{perm[i][1]}/msd.*')
