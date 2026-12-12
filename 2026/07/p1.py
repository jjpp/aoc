#!/usr/bin/python3

import sys
import re

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

p = {}

for l in ls:
    d = l.split(' ')
    k = d[0]
    if d[2] == 'at':
        p[k] = ('abs', *nums(d[3]))
    elif d[3] == 'from':
        p[k] = ('rel', d[4], *nums(d[2]))
    elif d[2] == 'between':
        p[k] = ('between', d[3], d[5])
    else:
        print("Unknown line format:", l)

print(p)

stack = []
def resolve(target):
    def is_abs(k):
        return p[k][0] == 'abs'

    if not is_abs(target):
        stack.append(target)

    while len(stack) > 0:
        print(stack)
        t = stack.pop()
        if p[t][0] == 'abs':
            continue
        elif p[t][0] == 'rel':
            a = p[t][1]
            if is_abs(a):
                p[t] = ('abs', p[a][1] + p[t][2], p[a][2] + p[t][3])
                continue
            else:
                stack.append(t)
                stack.append(a)
                continue
        elif p[t][0] == 'between':
            (a, b) = (p[t][1], p[t][2])
            if not is_abs(a):
                stack.append(t)
                stack.append(a)
                continue
            if not is_abs(b):
                stack.append(t)
                stack.append(b)
                continue
            p[t] = ('abs', int((p[a][1] + p[b][1]) / 2), int((p[a][2] + p[b][2]) / 2))

resolve('SHOVEL')
print(f"{p['SHOVEL'][1]},{p['SHOVEL'][2]}")

g = {}
for k in p:
    if p[k][0] == 'abs':
        g[p[k][1], p[k][2]] = 1

print(sorted(g.keys()))
