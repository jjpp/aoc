#!/usr/bin/python3

import sys
import re

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

n = nums(ls[0])[0]

ns = [[1, (i + 1) % n] for i in range(n) ]

i = 0
while ns[i][0] < n:
    j = ns[i][1]
    ns[i] = [ns[i][0] + ns[j][0], ns[j][1]]
    i = ns[j][1]


print(i + 1)

