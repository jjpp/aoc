#!/usr/bin/python3

import sys
import re

def nums(l):
    return list(map(int, re.findall("\\d+", l)))

ls = sorted([nums(l.strip()) for l in sys.stdin])

m = 0

for [a, b] in ls:
    if a > m:
        break
    m = max(b + 1, m)

print(m)

