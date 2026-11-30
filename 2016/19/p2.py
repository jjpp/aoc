#!/usr/bin/python3

import sys
import re

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

n = nums(ls[0])[0]

ns = list(range(1, n + 1))

i = 0
while len(ns) > 1:
    j = (i + int(len(ns) / 2)) % len(ns)
    ns.pop(j)
    if j < i:
        i -= 1
    i = (i + 1) % len(ns)

    if (len(ns) % 1000) == 0:
        print(len(ns))


print(ns[0])

