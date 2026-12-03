#!/usr/bin/python3

import sys
import re

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

X = len(ls)
Y = len(ls[0])
Z = max(X, Y)
c = 0

for x in range(X - 1):
    for y in range(Y - 1):
        for s in range(1, Z):
            if x + s >= X or y + s >= Y:
                continue
            if ls[x][y] == '#' and ls[x+s][y] == '#' and ls[x][y+s] == '#' and ls[x+s][y+s] == '#':
                c += 1

print(c)

