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
            for t in range(0, Z):
                if s == 0 and t == 0:
                    continue
                if y - t < 0:
                    continue
                if x + s >= X or x + t >= X or x + s + t >= X or y + s >= Y or y + s - t >= Y:
                    continue
                if y - t < 0 or y + s - t < 0:
                    continue
                if ls[x][y] == '#' and ls[x+s][y-t] == '#' and ls[x+t][y+s] == '#' and ls[x+s+t][y+s-t] == '#':
                    # print(c + 1, [(x,y), (x+s, y-t), (x+t, y+s), (x+s+t, y+s-t)])
                    c += 1

print(c)

