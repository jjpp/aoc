#!/usr/bin/python3

import sys
import re

ls = [l.strip() for l in sys.stdin]

ps = 'roygbv'
p = 'r'
d = 0

for n in ls[0]:
    i = ps.index(p)
    j = ps.index(n)
    if i == j:
        d += len(ps)
    else:
        d += (len(ps) + j - i) % len(ps)
    p = n

print(d)
    

