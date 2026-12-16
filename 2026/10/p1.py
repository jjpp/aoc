#!/usr/bin/python3

import sys
import re
from queue import PriorityQueue

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

groups = "\n".join(ls).split("\n\n")
ds = [(0, 1), (1, 0), (-1, 0), (0, -1)]

def solve_group(grp):
    g = grp.split("\n")
    dist = {}
    X = len(g)
    Y = len(g[0])
    q = PriorityQueue()
    
    for x in range(X):
        for y in range(Y):
            if g[x][y] == '@':
                q.put( (0, (x, y)) )

    while not q.empty():
        (d, p) = q.get()
        dist[p] = d
        
        for dr in ds:
            r = (p[0] + dr[0], p[1] + dr[1])
            if g[r[0]][r[1]] != '#' and (r not in dist or dist[r] > d):
                q.put( (d + 1, r) )
    
    shelters = 0
    for x in range(X):
        for y in range(Y):
            if g[x][y] == 'S':
                shelters += dist[x, y]
                # print("shelter at ", x, y, dist[x, y])

    # print("group:", shelters)

    return shelters
    
g_prod = 1
for grp in groups:
    g_prod *= solve_group(grp)

print(g_prod)
