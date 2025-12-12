#!/usr/bin/python3

import sys
import re

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

shapes = []

for i in range(6):
    j = 5 * i+1
    s = [ [ ls[j], ls[j+1], ls[j+2] ] ]
    s.append(len([x for x in ls[j] + ls[j+1] + ls[j+2] if x == '#']))
    print(s)
    shapes.append(s)


fits = 0
for l in ls[30:]:
    d = nums(l)
    x = d.pop(0)
    y = d.pop(0)

    area = sum([d[i] * shapes[i][1] for i in range(6)])
    fits += 1 if area <= x*y else 0


print(fits)
