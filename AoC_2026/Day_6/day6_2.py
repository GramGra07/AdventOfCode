import utils
import igraph as ig
import math
# Incorrect and I dont have enough time to learn why
lines = utils.getDay(6, False, "AoC_2026/Day_6/day6_2_demo.in").splitlines()
result = 0
adjList = {}
for line in lines:
    left, right = line.split('-')
    right = right.split(',')
    adjList[left] = right
    for adj in right:
        if str(adj) not in  adjList:
            adjList[str(adj)] = [left]
        else:
            adjList[str(adj)].append(left)
edgeList = []
for key in adjList.items():
    for adj in key[1]:
        edgeList.append((int(key[0]),int(adj)))
edgeList = sorted(edgeList, key=lambda item: item[0])
# print(edgeList)
g = ig.Graph.TupleList(edges=edgeList, directed=False)
g.simplify()
g.vs["name"] = [int(name) for name in g.vs["name"]]
one = (47,30)
two = (29,59)
three = (56,35)
target = 2026
def manhattanDistance(x,y,point):
    return abs(point[0]-x)+abs(point[1]-y)
class ManhattanCircle:
    def __init__(self, cx, cy, radius):
        self.cx = cx
        self.cy = cy
        self.r = radius
        u = cx + cy
        v = cx - cy
        self.u_min = u - radius
        self.u_max = u + radius
        self.v_min = v - radius
        self.v_max = v + radius

def intersect_circles(circles):
    u_min = max(c.u_min for c in circles)
    u_max = min(c.u_max for c in circles)
    v_min = max(c.v_min for c in circles)
    v_max = min(c.v_max for c in circles)
    return u_min, u_max, v_min, v_max

def uv_to_xy(u, v):
    return (u + v) // 2, (u - v) // 2
pathlen = manhattanDistance(three[0],three[1],one)/g.distances(g.vs.find(name=1), g.vs.find(name=3))[0][0]
r17 = (len(g.get_shortest_paths(g.vs.find(name=1), g.vs.find(name=target))[0])-1)*pathlen
r27 = (len(g.get_shortest_paths(g.vs.find(name=2), g.vs.find(name=target))[0])-1)*pathlen
r37 = (len(g.get_shortest_paths(g.vs.find(name=3), g.vs.find(name=target))[0])-1)*pathlen
oner = ManhattanCircle(one[0],one[1], r17)
twor = ManhattanCircle(two[0],two[1],r27)
threer = ManhattanCircle(three[0],three[1],r37)
lights = [oner, twor, threer]
for i in g.vs["name"]:
	search = i
	r1 = (len(g.get_shortest_paths(g.vs.find(name=1), g.vs.find(name=search))[0])-1)*pathlen
	r2 = (len(g.get_shortest_paths(g.vs.find(name=2), g.vs.find(name=search))[0])-1)*pathlen
	r3 = (len(g.get_shortest_paths(g.vs.find(name=3), g.vs.find(name=search))[0])-1)*pathlen
	s1 = ManhattanCircle(one[0],one[1], r1)
	s2 = ManhattanCircle(two[0],two[1],r2)
	s3 = ManhattanCircle(three[0],three[1],r3)
	# find intersection
	umin, umax, vmin, vmax = intersect_circles([s1,s2,s3])
	if umax == umin and vmin == vmax and math.copysign(umax,1) == math.copysign(vmax,1):
		x,y = uv_to_xy(umin,vmin)
		rs = (len(g.get_shortest_paths(g.vs.find(name=i), g.vs.find(name=target))[0])-1)*pathlen
		ss = ManhattanCircle(x, y, rs)
		lights.append(ss)
umin, umax, vmin, vmax = intersect_circles(lights)
x,y = uv_to_xy(umin, vmin)
result = f'{int(x)},{int(y)}'
print(result)
utils.assertion(result,6,2,2026)