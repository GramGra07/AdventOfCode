def findJ(bank)->int:
    # find 12 digits that concatonate to the largest number
    maxes = []
    prev = -1
    n = 12

    for a in range(n):
        start = prev+1
        end = len(bank)-(n-a)+1
        wind = bank[start:end]
        m = max(wind)
        idx = wind.index(m)
        maxes.append(m)
        prev = start+idx
    return int(''.join(maxes))


with open("day3_2.in","r") as f:
    total = 0
    lines = f.readlines()
    for line in lines:
        line = line.strip()
        if line:total+=findJ(line)
    print(total == 3121910778619)
    print(total)
