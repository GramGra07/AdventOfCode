import utils
from collections import deque
import random
lines = utils.getDay(7, False, "AoC_2026/Day_7/day7_1_demo.in").splitlines()
result = 0
coords = {}
toVisit = []
visitedLines = set()
tries = {}
for line in lines:
    if "is at" in line:
        first, second = line.split(" is at ")
        x,y = second.split(',')
        coords[first.strip()] = (int(x),int(y))
        visitedLines.add(line)
        tries[line] =1
    else:
        tries[line] = 1
        toVisit.append(line)
while toVisit:
	n = len(toVisit)
	line = toVisit[random.randint(0,n-1)]
	toVisit.remove(line)
	x = tries[line]
	if x > 1000:
		break
	tries[line]+=1
	if 'is' in line and 'from' in line and not (line in visitedLines):
		f = line.split(' is ')
		coord,s = f[1].split(' from ')
		end = f[0]
		if s in coords:
			# do coordinate transform
			dx,dy = coord.split(',')
			x,y = coords[s]
			# print(x,y,end)
			newx = eval(str(x)+str(dx))
			newy = eval(str(y)+str(dy))
			coords[end] = (newx,newy)
			visitedLines.add(line)
			continue
	if 'is' in line and 'between' in line and not (line in visitedLines):
		e,between = line.split(' is between ')
		s,f = between.split(' and ')
		if s in coords and f in coords:
			x1,y1 = coords[s]
			x2,y2 = coords[f]
			# print(s,x1,y1,f,x2,y2)
			coords[e] = (x1+((int(x2)-int(x1))/2), y1+((int(y2)-int(y1))/2))
			visitedLines.add(line)
			continue
	if line not in visitedLines:
		toVisit.append(line)
result = coords['SHOVEL']
print(result)
utils.assertion(result,7,1,2026)