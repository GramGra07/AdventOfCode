## Needed hint on this one...
import utils
lines = utils.getDay(4, False, "AoC_2026/Day_4/day4_1_demo.in").splitlines()
result = 0

for line in lines:
    for pathlen in range(1, len(line) + 1):
        for position in range(pathlen):
            values = set(line[position::pathlen])
            values.discard('?')
            # print(values)
            if len(values) > 1:
                break
        else:
            result+= pathlen
            break

print(result)
utils.assertion(result,4,1,2026)