with open('u10mo_table.csv', 'r') as f:
    jar = f.readlines()

jar = jar[1:]
foo = [[0 for i in range(7)] for j in range(6)]
for ii in range(7):
    tmp = jar[ii].split(',')
    for jj in range(6):
        foo[jj][ii] = float(tmp[jj + 1])

temp = [x for x in range(600, 1300, 100)]

