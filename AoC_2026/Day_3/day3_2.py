import utils
lines = utils.getDay(3, False, "AoC_2026/Day_3/day3_2_demo.in").splitlines()
result = 0
def isHash(tu):
    return '#' == lines[tu[1]][tu[0]]

for i in range(len(lines)-1):
    line = lines[i]
    for j in range(len(lines[i])-1):
        char = line[j]
        if char != '#':
            continue
        for h in range(j+1,len(lines[i])):
            for k in range(i,len(lines)-1):
                charn = lines[k][h]
                if charn == '#':
                    dx = h-j
                    dy = k-i
                    x0 = (j,i)
                    x1=(h,k)
                    x2 = x1[0]-dy,x1[1]+dx
                    x3 = x0[0]-dy,x0[1]+dx
                    
                    
                    if not(x2[0] >= 0 and x2[0] < len(line) and x2[1] >= 0 and x2[1]<= len(lines)-1):
                        continue
                    if not(x3[0] >= 0 and x3[0] < len(line) and x3[1] >= 0 and x3[1]<= len(lines)-1):
                        continue
                    check1 = isHash(x2)
                    check2 = isHash(x3)
                    if check1 and check2:
                        result+=1

print(result)
utils.assertion(result,3,2,2026)