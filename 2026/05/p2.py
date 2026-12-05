#!/usr/bin/python3

import sys
import re

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

d = 0

def push(d, cmd):
    if '*' in cmd:
        d = d * nums(cmd)[0]
    elif '/' in cmd:
        d = int(d / nums(cmd)[0])
    elif '->' in cmd:
        n = nums(cmd)
        d = int(str(d).replace(str(n[0]), str(n[1])))
    elif 'oct' in cmd:
        d = int(f"{d:o}")
    elif 'bksp' in cmd:
        if d > 9:
            d = int(d / 10)
        else:
            d = 0
    else:
        d = d * 10 + nums(cmd)[0]
    return d

reachable = {}
q = [0]
cmds = ls[0].split(' ')
while len(q):
    d = q.pop(0)
    if d in reachable or d > 9999:
        continue
    reachable[d] = 1
    for c in cmds:
        q.append(push(d, c))


print(sum(reachable.keys()))
