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
            if g[x][y] == 'S':
                q.put( (0, (x, y)) )

    while not q.empty():
        (d, p) = q.get()
        dist[p] = d
        
        for dr in ds:
            r = (p[0] + dr[0], p[1] + dr[1])
            if g[r[0]][r[1]] != '#' and (r not in dist or dist[r] > d):
                q.put( (d + 1, r) )

    robots = tuple([(x, y) for x in range(X) for y in range(Y) if g[x][y] == '@'])
    shelters = tuple([(x, y) for x in range(X) for y in range(Y) if g[x][y] == 'S'])
    ssum = 0

    rdist = dist
    dist = {}

    orig_sd = sum([rdist[r] for r in robots])
    q = PriorityQueue()
    q.put( (0, orig_sd, robots) )
    print([rdist[r] for r in robots])

    best = 9999999
    lastd = None
    while not q.empty():
        (d, sd, ps) = q.get()
        if ps in dist and dist[ps] < d:
            continue
        dist[ps] = d
        if d + sd > orig_sd * 1.1:
            continue
        #if d > sd * 2:
        #    continue
        if d != lastd:
            print(d, sd, q.qsize())
            lastd = d
        
        for dr in ds:
            rs = tuple([(p[0] + dr[0], p[1] + dr[1]) if g[p[0] + dr[0]][p[1] + dr[1]] != '#' else p for p in ps])
            if rs not in dist or dist[rs] > (d + 1):
                dist[rs] = d + 1
                q.put( (d + 1, sum([rdist[r] for r in rs]), rs) )
                if rs == shelters:
                    print("reached in ", d + 1, "steps, queue:", q.qsize())
                    return d + 1

    print("group reached:", dist[shelters])
    return dist[shelters]

    
    
g_prod = 1
for grp in groups:
    g_prod *= solve_group(grp)

print(g_prod)
