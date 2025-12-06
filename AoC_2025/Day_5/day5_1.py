import utils
lines = utils.getDay(5,False,'day5_1_demo.in').splitlines()

ranges = []
ids = []
total = 0

for line in lines:
    if '-' in line:
        start,end = line.split('-')
        r = range(int(start),int(end)+1)
        ranges.append(r)
    elif line == '':
        pass
    else:
        ids.append(int(line))
for id in ids:
    for r in ranges:
        if id in r:
            total += 1
            break

print(total)
print(3 in range(0,3))
utils.assertion(total,3,'demo')
utils.assertion(total,888,'past')
# second try!