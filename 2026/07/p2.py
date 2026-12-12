#!/usr/bin/python3

# does not work, check p4.py for real part 2 solution

import sys
import re

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

p = {}
alias = {}
tuples = {}

def update_alias(k, t):
    if t != k:
        print("aliasing:", t, "is an alias of", k)

    if k not in alias:
        alias[k] = t
    elif alias[k] > t:
        all_aliases = [j for j in alias.keys() if alias[j] == alias[k]]

        if not is_abs(k):
            if t in p:
                if is_abs(t) or alias[k] not in p:
                    p[alias[k]] = p[t]
                else:
                    p[alias[k]] += p[t]
        else:
            if alias[k] in p:
                p[t] = p[alias[k]]

        for j in all_aliases:
            alias[j] = t
            if p[alias[j]] != p[t]:
                print("diff", alias[j], t)
                print("  ", p[alias[j]], p[t])

def is_abs(k):
    return k in p and p[k][0] == 'abs'

def add_tuple(k, tpl):
    k = alias[k]
    if tpl in tuples:
        update_alias(k, tuples[tpl])
    else:
        tuples[tpl] = k

    if not is_abs(k):
        if k not in p:
            p[k] = []
        p[k].append(tpl)


def add_rel(k, t, a, b):
    add_tuple(alias[k], ('rel', alias[t], a, b))

for l in ls:
    d = l.split(' ')
    k = d[0]
    update_alias(k, k)

    if d[2] == 'at':
        p[k] = ('abs', *nums(d[3]))
    elif d[3] == 'from':
        (a, b) = nums(d[2])
        update_alias(d[4], d[4])
        add_rel(k, d[4], a, b)
        add_rel(d[4], k, -a, -b)
    elif d[2] == 'between':
        (a, b) = (d[3], d[5])
        update_alias(a, a)
        update_alias(b, b)
        add_tuple(k, ('between', a, b))
        add_tuple(a, ('vector', b, k))
        add_tuple(b, ('vector', a, k))
    else:
        print("Unknown line format:", l)
        exit(1)


changed = True
while changed:
    changed = False
    print("------")
    for t in p.keys():
        t = alias[t]
        if is_abs(t):
            continue

        for i in range(len(p[t])):
            r = p[t][i]
            if r[0] == 'rel':
                a = alias[r[1]]
                if is_abs(a):
                    p[t] = ('abs', p[a][1] + r[2], p[a][2] + r[3])
                    changed = True
                    break
                elif r[1] != a:
                    p[t][i] = ('rel', a, r[2], r[3])
            elif r[0] == 'between':
                (a, b) = (alias[r[1]], alias[r[2]])
                if is_abs(a) and is_abs(b):
                    p[t] = ('abs', int((p[a][1] + p[b][1]) / 2), int((p[a][2] + p[b][2]) / 2))
                    changed = True
                    break
                elif (a, b) != (r[1], r[2]):
                    p[t][i] = ('between', a, b)
            elif r[0] == 'vector':
                (a, b) = (alias[r[1]], alias[r[2]])
                if is_abs(a) and is_abs(b):
                    p[t] = ('abs', p[b][1] + p[b][1] - p[a][1], p[b][2] + p[b][2] - p[a][2])
                    changed = True
                    break
                elif (a, b) != (r[1], r[2]):
                    p[t][i] = ('vector', a, b)
            else:
                print("unknown rule", r)
                exit(1)

        if changed:
            print('resolved', t, p[t])
            break

for k in p.keys():
    if not is_abs(k):
        print(k, alias[k], p[k], p[alias[k]])
        for r in p[k]:
            if r[0] == 'rel' and is_abs(r[1]):
                print("  ", r[1])
            elif r[0] == 'between' or r[0] == 'vector':
                if is_abs(r[1]):
                    print("  ", r[1])
                if is_abs(r[2]):
                    print("  ", r[2])

for a in alias:
    if alias[a] != a:
        print(a, '->', alias[a])
        print("  ", p[a])
        print("  ", p[alias[a]])


print(f"{p[alias['SHOVEL']][1]},{p[alias['SHOVEL']][2]}")
print(f"{p[alias['X']][1]},{p[alias['X']][2]}")
