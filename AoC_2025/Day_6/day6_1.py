import utils
lines = utils.getDay(6,False,'day6_1_demo.in').splitlines()
n = len(lines)-1
arr = []
for line in lines:
    arr.append([i for i in line.split(' ') if i!=''])
total = 0
for i in range(len(arr[0])):
    this = 1
    if arr[n][i] == '+':

        for j in range(n):
            total += int(arr[j][i])
    else:
        for j in range(n):
            this *= int(arr[j][i])
        total += this

print(total)

utils.assertion(total,4277556,'demo')
utils.assertion(total,5316572080628,'correct')
