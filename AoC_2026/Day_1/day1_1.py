import utils
lines = utils.getDay(1, False, "AoC_2026/Day_1/day1_1_demo.in").splitlines()
numList = {}
for line in lines:
    intLine = int(line)
    if not intLine in numList:
        numList[intLine] = 1
    else:
        numList[intLine] +=1

sorted_scores = dict(sorted(numList.items(), key=lambda item: item[1]))
keys = list(sorted_scores.keys())
result = keys[-1]*keys[-2]*keys[-3]
print(result)