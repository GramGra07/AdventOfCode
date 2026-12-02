import utils
lines = utils.getDay(2, False, "AoC_2026/Day_2/day2_1_demo.in").splitlines()
line = lines[0]
result = 0
lengths = {}
def getCharByIndex(i):
    d = ["r","o","y","g","b","v"]
    return d[i%6]
for i in range (6):
    for j in range(0,6):
        r = j-i
        if r <= 0:
            r +=6
        lengths[f'{getCharByIndex(i)}{getCharByIndex(j)}'] = r
current = 0
for char in line:
    first = getCharByIndex(current)
    second = char
    key = f'{first}{second}'
    dist = lengths[key]
    current += dist
    result = current



print(result)
utils.assertion(result,2,1,2026)