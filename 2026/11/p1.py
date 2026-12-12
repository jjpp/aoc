#!/usr/bin/python3

import sys
import re

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

acc = 2026

for l in ls:
    c = l.split(' ')
    if len(c) > 5:
        if c[7] == '>' and not (acc > int(c[8])):
            continue
        if c[7] == '<' and not(acc < int(c[8])):
            continue
    if c[2] == 'acc':
        acc = acc + int(c[4])
    else:
        acc = int(c[2]) - acc

print(acc)
