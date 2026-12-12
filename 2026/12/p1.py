#!/usr/bin/python3

import sys
import re
from queue import PriorityQueue
fi = "\n".join([l.strip() for l in sys.stdin])

rooms = {r.split("\n\n")[0][6]: (r.split("\n\n")[1].split("\n"), r.split("\n\n")[2].split("\n")) for r in fi.split("\n\n\n") }

dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
d0 = 'drul'
d2 =['ul', 'ud', 'ur', 'lu', 'lr', 'ld', 'dl', 'du', 'dr', 'ru', 'rl', 'rd']
ff = { 'd': 'u', 'u': 'd', 'r': 'l', 'l': 'r' }

def raw_shortest(g):
    X = len(g)
    Y = len(g[0])

    #print("\n".join(g), "\n")

    def bfs(x, y):
        #print("bfs", x, y)
        dist = {}
        q = PriorityQueue()
        q.put( (1, (x, y)) )
        dist[x, y] = 1
        while not q.empty():
            (d, p) = q.get()
            for dr in dirs:
                (x, y) = (p[0] + dr[0], p[1] + dr[1])
                if 0 <= x < X and 0 <= y < Y and g[x][y] != '#':
                    if (x, y) not in dist or dist[x, y] > d + 1:
                        dist[x, y] = d + 1
                        q.put( (d + 1, (x, y) ) )
        return dist

    mx = int(X / 2)
    my = int(Y / 2)
    edges = ((X - 1, my), (mx, Y - 1), (0, my), (mx, 0))
    ds = {}
    for start_pos in edges:
        start = d0[edges.index(start_pos)]
        if start not in ds:
            ds[start] = {0: {}}
        if len(ds[start]) < len(edges) - 1:
            dist = bfs(*start_pos)
            for stop_pos in edges:
                stop = d0[edges.index(stop_pos)]
                if stop_pos in dist and dist[stop_pos] != 1:
                    ds[start][0][stop] = { 0: dist[stop_pos] }
        if len(ds[start][0]) == 0:
            del ds[start]

    return ds

def validate(r, l):
    for (d1, v1) in mdist[r][l].items():
        for (z1, v2) in v1.items():
            for (d2, v3) in v2.items():
                for (z2, dist) in v3.items():
                    if d2 not in mdist[r][l] or z2 not in mdist[r][l][d2] or d1 not in mdist[r][l][d2][z2] or z1 not in mdist[r][l][d2][z2][d1] or mdist[r][l][d2][z2][d1][z1] != dist:
                        print("miscmatch", r, l, d1, z1, d2, z2)
                        exit(1)

mdist = {}

for r in sorted(rooms.keys()):
    mdist[r] = { 0: raw_shortest(rooms[r][1]) }
    validate(r, 0)

def shortest(room, level):
    recmap = rooms[room][0]
    X = len(recmap)
    Y = len(recmap[0])

    def bfs(frm, x, y, z):
        dist = {}
        q = PriorityQueue()
        q.put( (1, (frm, x, y, z)) )
        dist[frm, x, y] = { z: 1 }

        #print("\n\nchecking from", frm, x, y, z)

        while not q.empty():
            (d, (frm, x, y, z)) = q.get()

            rmc = recmap[x][y]

            if (frm, x, y) in dist and z in dist[frm, x, y] and dist[frm, x, y][z] < d:
                continue

            # print("at", frm, x, y, f"'{rmc}'", z, dist[frm, x, y][z])

            if frm not in mdist[rmc][level - 1]:
                # print("no entry from", frm)
                continue

            if z not in mdist[rmc][level - 1][frm]:
                # print("no entry from", frm, "with index", z)
                continue

            # print("     ", mdist[rmc][level - 1][frm][z])

            def check(dr, x, y, z, d):
                if (dr, x, y) not in dist or z not in dist[dr, x, y] or dist[dr, x, y][z] > d:
                    if (dr, x, y) not in dist:
                        dist[dr, x, y] = {}
                    # print(" updating", dr, x, y, z, " to ", d)
                    dist[dr, x, y][z] = d
                    q.put( (d, (dr, x, y, z)) )

            for dr in d0:
                if dr not in mdist[rmc][level - 1][frm][z]:
                    continue

                dp = dirs[d0.index(dr)]
                for (z1, ddiff) in mdist[rmc][level - 1][frm][z][dr].items():
                    check(dr, x, y, z1, d + ddiff - 1)
                    (x_, y_) = (x + dp[0], y + dp[1])

                    if not (0 <= x_ < X and 0 <= y_ < Y):
                        continue

                    r2 = recmap[x_][y_]

                    if ff[dr] in mdist[r2][level - 1] and z1 in mdist[r2][level - 1][ff[dr]]:
                        check(ff[dr], x_, y_, z1, d + ddiff)

        return dist

    def edgevalues(dist, bd, bz):
        m = {}

        for x in range(X):
            for (y, dr) in [(0, 'l'), (Y - 1, 'r')]:
                if (dr, x, y) not in dist:
                    continue
                m[dr] ={ (x + z * X): dist[dr, x, y][z] for z in dist[dr, x, y] if not (dr == bd and x + z * X == bz and dist[dr, x, y][z] == 1)}
                if len(m[dr]) == 0:
                    del m[dr]
                

        for y in range(Y):
            for (x, dr) in [(0, 'u'), (X - 1, 'd')]:
                if (dr, x, y) not in dist:
                    continue
                m[dr] = { (y + z * Y): dist[dr, x, y][z] for z in dist[dr, x, y] if not (dr == bd and y + z * Y == bz and dist[dr, x, y][z] == 1)}
                if len(m[dr]) == 0:
                    del m[dr]

        return m

    if level not in mdist[room]:
        mdist[room][level] = {}

    for x in range(X):
        for (y, dr) in [(0, 'l'), (Y - 1, 'r')]:
            r = rooms[room][0][x][y]
            if dr not in mdist[r][level - 1]:
                continue
            for z in mdist[r][level - 1][dr].keys():
                dist = bfs(dr, x, y, z)
                if dr not in mdist[room][level]:
                    mdist[room][level][dr] = {}
                ev = edgevalues(dist, dr, z * X + x)
                if len(ev) > 0:
                    mdist[room][level][dr][z * X + x] = ev

                      
    for y in range(Y):
        for (x, dr) in [(0, 'u'), (X - 1, 'd')]:
            r = rooms[room][0][x][y]
            if dr not in mdist[r][level - 1]:
                continue
            for z in mdist[r][level - 1][dr].keys():
                dist = bfs(dr, x, y, z)
                if dr not in mdist[room][level]:
                    mdist[room][level][dr] = {}
                ev = edgevalues(dist, dr, z * Y + y)
                if len(ev) > 0:
                    mdist[room][level][dr][z * Y + y] = ev

for l in range(1, 9):
    for r in rooms:
        shortest(r, l)
        validate(r, l)


shortest('T', 9)
print(min([min(z['r'].values()) for z in mdist['T'][9]['l'].values() if 'r' in z]) - 1)

