#!/usr/bin/python3

import sys
import re

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

n = nums(ls[0])[0]

ns = [[1, (i + 1) % n, (n + i - 1) % n] for i in range(n) ]

i = 0
j = int(len(ns) / 2) 
m = n
while m > 1:
    k = ns[j][1] if m % 2 == 0 else j
#    print("stealer", i+1, "target", k+1, ns[i], ns[j], ns[k])
    ns[i][0] = ns[i][0] + ns[k][0]
    ns[ns[k][2]][1] = ns[k][1]
    ns[ns[k][1]][2] = ns[k][2]
    i = ns[i][1]
    j = ns[j][1]
    m -= 1


print(i + 1)

