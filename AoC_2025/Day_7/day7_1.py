import utils
lines = utils.getDay(7,False,'day7_1_demo.in').splitlines()

beamX = []
beamX.append(lines[0].find('S'))
searchLine = '^'
total = 0
for line in lines[1:]:
    if searchLine in line:
        for j,char in enumerate(line):
            if char == searchLine:
                print(j)
                r = len(beamX)
                if j in beamX:
                    add1 = j - 1
                    add2 = j + 1
                    total += 1
                    print(beamX)
                    beamX.remove(j)
                    if add1 not in beamX:
                        beamX.append(add1)
                    if add2 not in beamX:
                        beamX.append(add2)
print(len(beamX))
print(total)
utils.assertion(total,21,'demo')
utils.assertion(total,1613,'past')
#FIRST TRY