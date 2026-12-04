import utils
lines = "".join(utils.getDay(4, False, "AoC_2026/Day_4/day4_2_demo.in").splitlines())
result = 0
line = lines
for pathlen in range(1, len(line) + 1):
    for position in range(pathlen):
        values = set(line[position::pathlen])
        values.discard('?')
        if len(values) > 1:
            break
    else:
        result+= pathlen
        break

print(result)
utils.assertion(result,4,2,2026)