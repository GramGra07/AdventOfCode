import utils
import igraph as ig
import matplotlib.pyplot as plt
lines = utils.getDay(6, False, "AoC_2026/Day_6/day6_1_demo.in").splitlines()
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
g = ig.Graph.TupleList(edges=edgeList, directed=False)
ecc = g.eccentricity()
min_ecc = min(ecc)
center = [g.vs[i]["name"] for i, e in enumerate(ecc) if e == min_ecc]
print(center[0])
utils.assertion(result,6,1,2026)