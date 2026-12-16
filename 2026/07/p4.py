#!/usr/bin/python3

import sys
import re
from z3 import Solver, Int, Real

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

v = {}
sys = Solver()

def check_var(j):
    if j  not in v:
        v[j] = (Real(j + "_x"), Real(j + "_y"))

for l in ls:
    d = l.split(' ')
    k = d[0]
    check_var(k)
    if d[2] == 'at':
        (x, y) = nums(d[3])
        sys.append(v[k][0] == x)
        sys.append(v[k][1] == y)
    elif d[3] == 'from':
        a = d[4]
        (x, y) = nums(d[2])
        check_var(a)
        sys.append(v[k][0] == v[a][0] + x)
        sys.append(v[k][1] == v[a][1] + y)
    elif d[2] == 'between':
        (a, b) = (d[3], d[5])
        check_var(a)
        check_var(b)
        sys.append(2 * v[k][0] == v[a][0] + v[b][0])
        sys.append(2 * v[k][1] == v[a][1] + v[b][1])
    else:
        print("Unknown line format:", l)

print(sys.check())
m = sys.model()
#for k in sorted(v.keys()):
for k in ['SHOVEL', 'X']:
    print(k, f": {m[v[k][0]]},{m[v[k][1]]}")


