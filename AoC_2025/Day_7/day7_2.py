import utils
lines = utils.getDay(7,False,'day7_1_demo.in').splitlines()
# now we need to switch to check how many timelines are made with beams only being split into a single side instead of left and right
import collections
activeBeams = collections.defaultdict(int)
activeBeams[lines[0].find('S')] = 1
searchLine = '^'
total = 0
for line in lines[1:]:
    nextActiveBeam = collections.defaultdict(int)
    for col,cnt in list(activeBeams.items()):
        if col < 0 or col >= len(lines):
            continue
        char = line[col]
        if char == '.':
            nextActiveBeam[col] += cnt
        elif char == searchLine:
            nextActiveBeam[col -1] += cnt
            nextActiveBeam[col +1] += cnt
    activeBeams = nextActiveBeam
total = sum(activeBeams.values())

print(sum(activeBeams.values()))
utils.assertion(total,40,'demo')
utils.assertion(total,48021610271997,'past')
# first try as well!