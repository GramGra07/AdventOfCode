import utils
lines = utils.getDay(5,False,'day5_1_demo.in').splitlines()

ranges = []
for line in lines:
    if '-' in line:
        r = range(int(line.split('-')[0]),int(line.split('-')[1])+1)
        for i in r:
            print("working")
            if i not in ranges:
                ranges.append(i)
print(len(ranges))
utils.assertion(len(ranges),14,'demo')
utils.assertion(len(ranges),344378119285354,'past')
