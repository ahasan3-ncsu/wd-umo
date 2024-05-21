import sys
from statistics import mean, stdev

file = sys.argv[1]
print(file)

with open(file, 'r') as f:
    jar = f.readlines()

x = []; z = []
for line in jar:
    tmp = line.split()
    x.append(float(tmp[0]))
    z.append(float(tmp[1]))

max1 = max(x); min1 = min(x)
x.remove(max1); x.remove(min1)

max2 = max(z); min2 = min(z)
z.remove(max2); z.remove(min2)

print(mean(x), stdev(x))
print(mean(z), stdev(z))
