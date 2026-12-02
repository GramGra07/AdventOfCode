import utils
lines = utils.getDay(2, False, "AoC_2026/Day_2/day2_2_demo.in").splitlines()
line = list(lines[0])
result = 0
lengths = {}
def getCharByIndex(i):
    d = ["r","o","y","g","b","v"]
    return d[i%6]
for i in range (6):
    l1 = {}
    for j in range(0,6):
        r = j-i
        if r <= 0:
            r +=6
        l1[getCharByIndex(j)] = r
    lengths[f'{getCharByIndex(i)}'] = dict(sorted(l1.items(), key=lambda item: item[1]))
current = 0
path = ''
for i in range(len(line)):
    char = getCharByIndex(current)
    options = lengths[char]
    for j in range(len(options)-1,-1,-1):
        opt = list(options.keys())[j]
        if opt in line:
            path += opt
            line.remove(opt)
            break

for i in range (6):
    for j in range(0,6):
        r = j-i
        if r <= 0:
            r +=6
        lengths[f'{getCharByIndex(i)}{getCharByIndex(j)}'] = r
current = 0
for char in path:
    first = getCharByIndex(current)
    second = char
    key = f'{first}{second}'
    dist = lengths[key]
    current += dist
    result = current


print(result)
utils.assertion(result,2,2,2026)