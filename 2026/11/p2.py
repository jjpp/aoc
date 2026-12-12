#!/usr/bin/python3

import sys
import re

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

values = set([(2026, 2026)])

def revpair(a, b, p):
    p = (a*(p[0] - b), a*(p[1] - b))
    return p if p[0] < p[1] else (p[1], p[0])

def filter(ps, op, limit):
    if op == '>':
        return set([(max(p[0], limit + 1), p[1]) for p in ps if p[1] > limit])
    else: # op == < 
        return set([(p[0], min(p[1], limit - 1)) for p in ps if p[0] < limit])

def join(ps):
    qs = sorted(list(ps))
    ps |= set([(a[0], b[1]) for (a, b) in zip(qs, qs[1:]) if (a[0] <= b[0] <= a[1] + 1)])
    qs = sorted(list(ps))
    ps -= set([a for (a, b) in zip(qs, qs[1:]) if b[0] <= a[0] <= a[1] <= b[1]])
    return ps

for l in reversed(ls):
    c = l.split(' ')
    old_values = values

    (a, b) = (1, int(c[4])) if c[2] == 'acc' else (-1, int(c[2]))
    if len(c) > 5:
        d = int(c[8])
        new_values = [revpair(a, b, p) for p in values]
        if c[7] == '>':
            values = filter([v for v in values], '<', d + 1) | filter(new_values, '>', d)
        if c[7] == '<':
            values = filter([v for v in values], '>', d - 1) | filter(new_values, '<', d)
    else:
        values = set([revpair(a, b, p) for p in values])
    values = join(values)

print(sum([a[1] - a[0] + 1 for a in values]))
