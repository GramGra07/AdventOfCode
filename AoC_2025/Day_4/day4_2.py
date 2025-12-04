import utils
lines = [list(line) for line in utils.getDay(4, False, 'day4_1_demo.in').splitlines()]
def checkSpotsAround(x, y):
    top = max(0, x - 1)
    bottom = min(len(lines), x + 2)
    left = max(0, y - 1)
    right = min(len(lines[0]), y + 2)
    x_indexes = range(left,right)
    y_indexes = range(top,bottom)
    # print(x_indexes,y_indexes)
    total = 0
    for r in y_indexes:
        for c in x_indexes:
            if (r == x and c == y):
                continue
            if lines[r][c] == '@':
                total += 1
    if total<4:
        lines[x][y] = 'x'
    print(x,y,total)
    return total < 4
total = 0
past = -1
while total != past:
    past = total
    for i,line in enumerate(lines):
        for j,char in enumerate(line):
            if char == '@':
                total += checkSpotsAround(i,j)
    print(total,past)
print(total)
utils.assertion(total,43,"demo")
utils.assertion(total,8587,"correct")