import utils
import random
lines = utils.getDay(7, False, "AoC_2026/Day_7/day7_2_demo.in").splitlines()
result = 0
coords = {}
toVisit = []
visitedLines = set()
tries = {}
unsolved = set()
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
		unsolved.add(line)
		continue
	tries[line]+=1
	if 'is' in line and 'from' in line and not (line in visitedLines):
		f = line.split(' is ')
		coord,s = f[1].split(' from ')
		end = f[0]
		if end in coords:
			x1,y1 = coords[end]
			dx,dy = coord.split(',')
			newx = eval(f'{x}-{dx}')
			newy = eval(f'{y}-{dy}')
			coords[s] = (newx,newy)
			visitedLines.add(line)
			continue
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
		if s.strip() not in coords and f in coords and e in coords:
			x1,y1 = coords[e]
			fx,fy = coords[f]
			newx = x1+(x1-fx)
			newy = y1+(y1-fy)
			coords[s] = (newx,newy)
			visitedLines.add(line)
			continue
		if s in coords and f in coords:
			x1,y1 = coords[s]
			x2,y2 = coords[f]
			# print(s,x1,y1,f,x2,y2)
			coords[e] = (x1+((int(x2)-int(x1))/2), y1+((int(y2)-int(y1))/2))
			visitedLines.add(line)
			continue
	if line not in visitedLines:
		toVisit.append(line)
ma = {}
for line in unsolved:
	first, second = line.split(' is ')
	arg3 = ''
	if 'between' in second:
		second = second.split('between ')[1]
		arg1, arg2 = second.split(' and ')
		arg3 = 'between'
	if 'from' in second:
		arg1, arg2 = second.split(' from ')
		arg3='from'
	if first not in ma:
		ma[first] = [[arg3,arg1,arg2]]
	else:
		ma[first].append([arg3,arg1,arg2])
for ans in ma.items():
	if len(ans[1]) >=3:
		print(ma[ans[0]])
result = coords['X']
print(result)
utils.assertion(result,7,2,2026)