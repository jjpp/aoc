#!/usr/bin/python3

import sys
import re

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

#print(check)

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

def fix(n):
    #print("fix", n)
    if re.match(".?#.?#.?#", n):
        #print(' 3 #')
        return '#'

    if re.match(".?\\..?\\..?\\.", n):
        #print(' 3 .')
        return '.'

    if re.match("c.?c.?c", n):
        print("Impossible state:", n)
        exit(1)

    ms = {
            '##cc': '7',
            '#c#c': '-',
            '#cc#': 'F',
            'c##c': 'J',
            'c#c#': '|',
            'cc##': 'L',
    }

    fs = [ms[m] for m in ms if re.match(n, m)]
    #print("found:", fs)
    if len(fs) == 1:
        return fs[0]
    elif len(fs) > 0:
        return '.'

    print("No match in fix?", n)
    exit(1)

def printgrid(c = None):
    for x in range(X):
        print("".join([g[x, y] if not c or c[0] != x or c[1] != y else '?' for y in range(Y)]))
    print()


while len(check) > 0:
    c = list(check)[0]
    #print("checking", c, g[c])
    check.remove(c)
    if g[c] != '.':
        continue

    # printgrid(c)

    n = nbrs(*c)
    f = fix(n)
    if f != g[c]:
        g[c] = f
        for d in recheck(n):
            #print("readding", d)
            check.add( (c[0] + d[0], c[1] + d[1]) )

#printgrid()

cost = 0
costs = { '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '#': 0, '.': 0 }
for x in range(X):
    for y in range(Y):
        cost += costs[g[x, y]] * (1 + x + 1000 * y)
#        print(x, y, cost, g[x, y], costs[g[x, y]], (1 + x + 1000 * y))

print(cost)
