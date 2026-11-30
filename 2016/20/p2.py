#!/usr/bin/python3

import sys
import re

def nums(l):
    return list(map(int, re.findall("\\d+", l)))

ls = sorted([nums(l.strip()) for l in sys.stdin])

m = 0

ps = []
for [a, b] in ls:
    ps.append(a)
    ps.append(b + 1)
ps.append(65536 * 65536)

ps = sorted(ps)

def in_list(i):
    return any([a <= i <= b for [a, b] in ls])

c = 0
for i in range(len(ps) - 1):
    if not in_list(ps[i]):
        c += ps[i + 1] - ps[i]


print(c)

