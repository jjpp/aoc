#!/usr/bin/python3

import sys
import re
from copy import deepcopy

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

g = {}
X = len(ls)
Y = len(ls[0])
check = set()

for x in range(X):
    for y in range(Y):
        g[x, y] = ls[x][y]
        if g[x, y] == '.':
            check.add( (x, y) )

for x in range(X):
    g[x, -1] = g[x, Y] = '#'
for y in range(Y):
    g[-1, y] = g[X, y] = '#'

def nbrs( x, y ):
    def m(p, c):
        if p == '#':
            return p
        if p == '.':
            return '.'
        return 'c' if p in c else '#'

    return m(g[x - 1, y], 'F7|') + m(g[x, y + 1], 'J7-') + m(g[x + 1, y], 'JL|') + m(g[x, y - 1], 'LF-')

def recheck(n):
    dd = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    return [dd[i] for i in range(4) if n[i] == '.']

def fix(n, multi = False):
    if re.match(".?#.?#.?#", n):
        if '.' in n:
            return '#'
        else:
            return False

    if not multi and re.match(".?\\..?\\..?\\.", n):
        return '.'

    if re.match("c.?c.?c", n):
        return False

    ms = {
            '##cc': '7',
            '#c#c': '-',
            '#cc#': 'F',
            'c##c': 'J',
            'c#c#': '|',
            'cc##': 'L',
    }

    fs = [ms[m] for m in ms if re.match(n, m)]
    if len(fs) == 1:
        return fs[0]
    elif len(fs) > 0:
        return fs if multi else '.'

    print("No match in fix?", n)
    exit(1)

def printgrid(c = None):
    for x in range(X):
        print("".join([g[x, y] if not c or c[0] != x or c[1] != y else '?' for y in range(Y)]))
    print()


while len(check) > 0:
    c = list(check)[0]
    check.remove(c)
    if g[c] != '.':
        continue

    # printgrid(c)

    n = nbrs(*c)
    f = fix(n)
    if f != g[c]:
        g[c] = f
        for d in recheck(n):
            check.add( (c[0] + d[0], c[1] + d[1]) )

printgrid()

def cost(g):
    cost = 0
    costs = { '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '#': 0, '.': 0 }
    for x in range(X):
        for y in range(Y):
            cost += costs[g[x, y]] * (1 + x + 1000 * y)
    return cost

def connected(c):
    dd = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    n = nbrs(*c)
    return [(c[0] + dd[i][0], c[1] + dd[i][1]) for i in range(4) if n[i] == 'c']

def is_connected():
    wires = [(x, y) for x in range(X) for y in range(Y) if g[x, y] != '#']
    cc = set([wires[0]])
    unseen = set(wires)

    while len(cc) > 0:
        c = list(cc)[0]
        unseen.remove(c)
        cc.remove(c)
        new = set([nn for nn in connected(c) if nn in unseen])
        cc |= new

    return len(unseen) == 0

ns = {
    'F': [ (1, 0), (0, 1) ],
    'J': [ (-1, 0), (0, -1) ],
    'L': [ (-1, 0), (0, 1) ],
    '7': [ (0, -1), (1, 0) ],
    '|': [ (1, 0), (-1, 0) ],
    '-': [ (0, -1), (0, 1) ],
}

def is_part_of_closed_loop(c):
    seen = set()
    while True:
        seen.add(c)
        (a, b) = ns[g[c]]
        a_ = (c[0] + a[0], c[1] + a[1])
        b_ = (c[0] + b[0], c[1] + b[1])
        n = a_ if not a_ in seen else b_
        if n in seen:
            return True
        if g[n] == '.':
            return False
        if g[n] == '#':
            print("Fail?", c, n, g[c], g[n])
            exit(1)
        c = n


check = set([(x, y) for x in range(X) for y in range(Y) if g[x, y] == '.'])

bt = []
seen_grid = set()

c = None
for x in range(X):
    for y in range(Y):
        if g[x, y] in ns:
            c = (x, y)
            break
    if c != None:
        break

seen = set()
while True:
    while True:
        seen.add(c)
        (a, b) = ns[g[c]]
        a_ = (c[0] + a[0], c[1] + a[1])
        b_ = (c[0] + b[0], c[1] + b[1])
        n = a_ if not a_ in seen else b_

        if n in seen:
            break

        if g[n] in ns:
            c = n
            continue

        if g[n] == '.':
            # pick next direction
            n_ = nbrs(*n)
            f = fix(n_, multi = True)
            print("at", n, f, n_)
            if isinstance(f, list):
                for f_ in f:
                    g[n] = f_
                    print(n)
                    # try to keep close to the already filled area
                    #if g[n] == '-' and g[n[0] - 1, n[1]] == '.' and g[n[0] + 1, n[1]] == '.':
                    #    continue
                    #if g[n] == '|' and g[n[0], n[1] - 1] == '.' and g[n[0], n[1] + 1] == '.':
                    #    continue
                    bt.append(deepcopy( (g, n, seen) ))
                break
            else:
                if f == False:
                    break
                elif f == '.':
                    break
                else:
                    g[n] = f


        if g[n] == '#':
            print("Fail?", c, n, g[c], g[n])
            exit(1)

        c = n
    
    if len([(x, y) for x in range(X) for y in range(Y) if g[x, y] == '.']) > 0:
        #printgrid(n)
        #print(len(bt))
        (g, c, seen) = bt.pop()
        continue
    else:
        break

print(cost(g))
