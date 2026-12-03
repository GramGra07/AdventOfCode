import utils
lines = utils.getDay(3, False, "AoC_2026/Day_3/day3_1_demo.in").splitlines()
result = 0
for i in range(len(lines)-1):
    line = lines[i]
    for j in range(len(lines[i])-1):
        char = line[j]
        if char != '#':
            continue
        for h in range(j+1,len(lines[i])):
            charN = line[h]
            # print(line, charN)
            if charN == '#':
                distance = h-j
                # check below for the 4 and add
                if i + distance < len(lines):
                    sqLine = lines[i+distance]
                    check1 = sqLine[j] == '#'
                    check2 = sqLine[h] == '#'
                    # print(sqLine, distance, i, sqLine[j], sqLine[h])
                    if check1 and check2:
                        result+=1

print(result)
utils.assertion(result,3,1,2026)