#!/usr/bin/python3

import sys
import re
from collections import Counter

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

c = Counter([nums(l)[0] for l in ls])

ns = sorted(list(c.keys()), key = lambda a: c[a])

print(ns[-1] * ns[-2] * ns[-3])
print(ns[0] * ns[1] * ns[2])

