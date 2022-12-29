import numpy as np

with open('u12mo.avg', 'r') as f:
    jar = f.readlines()

jar = jar[2:]
foo = []
for ii in range(7):
    foo.append(float(jar[ii].split()[5]))

temp = [x for x in range(600, 1300, 100)]
k = 8.617e-5
x = [1/k/t for t in temp]

y = [np.log(d) for d in foo]
m, b = np.polyfit(x, y, 1)
print(np.exp(b), -m)
