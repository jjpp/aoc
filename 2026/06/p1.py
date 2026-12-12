#!/usr/bin/python3

import sys
import re
from collections import Counter

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("\\d+", l)))

g = {}
e = {}

for l in ls:
    ns = nums(l)
    x = ns.pop(0)
    for y in ns:
        g[x, y] = 1
        g[y, x] = 1

        if x in e:
            e[x].append(y)
        else:
            e[x] = [y]

        if y in e:
            e[y].append(x)
        else:
            e[y] = [x]

ex = {}
for i in range(len(e)):
    ex[i] = [x for x in e if len(e[x]) == i]

G = {}
pos = {}
minx = miny = maxx = maxy = 0

ks = list(e.keys())
k = ex[4][0]
pos[k] = (0, 0)
G[0, 0] = k
ks.remove(k)

d = [(1, 0), (0, 1), (-1, 0), (0, -1)]
check = list(e[k])

def adj(a, b):
    return (abs(a[0] - b[0]) + abs(a[1] - b[1])) == 1

def nbs_ok(k, x, y):
    # # print("nbs_ok", k, x, y)
    for f in e[k]:
        if f in pos:
            if not adj(pos[f], (x, y)):
                # print("not adjacent with", f)
                return False
        else:
            for h in e[f]:
                if h in pos:
                    if h not in e[k] and adj(pos[h], (x, y)):
                        return False
                    adjacent = [(x + dx, y + dy) for (dx, dy) in d]
                    fis = [fi for fi in adjacent if fi not in G and adj(fi, (x, y)) and adj(fi, pos[h])]
                    if len(fis) == 0:
                        # print("not secondary-adjancent with", h, "after", f)
                        return False
    for (dx, dy) in d:
        (x_, y_) = (x + dx, y + dy)
        # print("checking potential neighbor", x_, y_)
        if (x_, y_) in G and G[x_, y_] not in e[k]:
            # print("unallowed neighbor at", x_, y_)
            return False
        for (dx_, dy_) in d:
            (x__, y__) = (x_ + dx_, y_ + dy_)
            if (x__, y__) in G:
                # print("secondary nbr at", x__, y__, G[x__, y__])
                #for j in e[k]:
                    # print("e6", e[6])
                    # print(j, j in e[G[x__, y__]], e[G[x__, y__]], j in pos, ((x_, y_) in G and G[x_, y_] == j))
                if len([j for j in e[k] if j in e[G[x__, y__]] and (j not in pos or ((x_, y_) in G and G[x_, y_] == j))]) == 0:
                    # print("secondary unallowed neighbor", G[x__, y__], "at", x__, y__, "pver", x_, y_)
                    return False
    return True

def printgrid():
    for x in range(minx, maxx + 1):
        o = f"{x:4}:"
        p = "     "
        for y in range(miny, maxy + 1):
            o += f"({G[x, y]:5}){"-" if (x, y + 1) in G and (x, y) in G and G[x, y + 1] in e[G[x, y]] else " "}" if (x, y) in G else "     "
            p += "   |    " if (x + 1, y) in G and (x, y) in G and G[x + 1, y] in e[G[x, y]] else "        "
        print(o)
        print(p)


while len(ks) > 0:
    if len(check) == 0:
        # print("Kontrollitavad said otsa, len(ks) = ", len(ks))
        exit(1)

    cc = Counter(check)
    k = sorted(cc.keys(), key = lambda x: -cc[x])[0]
    # print("assigning", k, cc)
    while k in check:
        check.remove(k)

    nbs = [pos[l] for l in e[k] if l in pos]
    # print("neighbors:", len(nbs), nbs)
    
    if len(nbs) == 4:
        xs = [n[0] for n in nbs]
        ys = [n[1] for n in nbs]
        x = sorted(xs)[1]
        y = sorted(ys)[1]
        
    elif len(nbs) == 3:
        xs = [n[0] for n in nbs]
        ys = [n[1] for n in nbs]

        x = sorted(xs)[1]
        y = sorted(ys)[1]
    elif len(nbs) == 2:
        xs = [n[0] for n in nbs]
        ys = [n[1] for n in nbs]

        if xs[0] == xs[1] or ys[0] == ys[1]:
            x = int(sum(xs) / 2)
            y = int(sum(ys) / 2)
        else:
            # print("lrn2, diagonal", xs, ys)
            (x, y) = (xs[0], ys[1]) if (xs[0], ys[1]) not in pos and nbs_ok(k, xs[0], ys[1]) else (xs[1], ys[0])
    elif len(nbs) == 1:
        (x_, y_) = nbs[0]
        found = None
        for (dx, dy) in d:
            (x, y) = (x_ + dx, y_ + dy)
            # print("checking", x, y)
            if (x, y) in G:
                # print("taken")
                continue
            if not nbs_ok(k, x, y):
                # print("nbs not ok")
                continue
            found = (x, y)
            break

        if found == None:
            # print("Did not find a place for", k)
            exit(1)
    else:
        # print("To be checked but no neighbors:", k)
        exit(1)
    
    if (x, y) in G:
        # print("Pos ", x, y, " is already taken?", nbs, e[k])
        exit(1)

    # print("assigning to", (x, y))
    G[x, y] = k
    pos[k] = (x, y)
    check += [f for f in e[k] if f not in pos]
    # print(check)
    minx = min(minx, x)
    maxx = max(maxx, x)
    miny = min(miny, y)
    maxy = max(maxy, y)
    ks.remove(k)

# printgrid()

(cx, cy) = (int((minx + maxx) / 2), int((miny + maxy) / 2))
print(G[cx, cy])

t = [(47, 30), (29, 59), (56, 35), 2026]
#t = [(11, 20), (10, 22), (12, 20), 7]

# both axises had to be flipped, no rotation, luckily
(sx, sy) = (t[0][0] + pos[1][0], t[0][1] + pos[1][1])

print(f"{-pos[t[3]][0] + sx},{-pos[t[3]][1] + sy}")
