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
found = {}

def ar(k):
    if k not in alias:
        alias[k] = k
    return alias[k]

def is_final(k):
    return k in p and len(p[k]) == 1 and list(p[k])[0][0] == 'abs'

def is_found(k):
    k = ar(k)
    if is_final(k):
        v = list(p[k])[0][2]
        if k in found:
            if v != found[k]:
                print("mismatch in found:", found[k], p[k])
                exit(1)
        else:
            found[k] = v
        return True
    return False

def update_alias(k, l):
    #print("update_alias(", k, l, ")")
    if k not in alias:
        #print("a new alias")
        alias[k] = l
    elif alias[k] == l:
        # nop
        ...
        #print("an existing alias")
    else:
        #print("complex case")
        m = alias[k]
        if l >= m: # prefer, replace m everywhere
            #print("old alias is better", l, m)
            (l, m) = (m, l)
        else:
            ...
            #print("new alias is better", l, m)

        for a in alias.keys():
            if alias[a] == m:
                alias[a] = l

        for t in tuples.keys():
            if tuples[t] == m:
                tuples[t] = l

        if m in p:
            if l in p and not is_final(m) and not is_final(l):
                #print("merge:", p[l], p[m])
                p[l] |= p[m]
            else:
                #print("replace:", p[m], p[l] if l in p else None)
                p[l] = p[m]
            del p[m]
            #print("merged:", l, p[l])

        alias[m] = l

    to_fix = []
    for m in p.keys():
        for tpl in p[m]:
            tpl_ = (tpl[0], tuple([ar(j) for j in tpl[1]]), tpl[2])
            if tpl_ != tpl:
                #print("tpl replacement", l, m, tpl, tpl_)
                to_fix.append((m, tpl, tpl_))

    for (m, old, new) in to_fix:
        p[m].remove(old)
        add_tuple(m, new)
                

def add_tuple(k, tpl):
    #print("add_tuple:", k, tpl)
    if tpl in tuples:
        if tuples[tpl] == k:
            # this tuple is already bound to this k?
            ...
            #print("this node already has this tuple", p[k])
            return False
        else:
            #print("this tuple already is at", tuples[tpl], p[tuples[tpl]])
            update_alias(k, tuples[tpl])
            return False
    else:
        #print("a new tuple")
        tuples[tpl] = k
        if k not in p:
            p[k] = set([])

        if tpl[0] == 'abs':
            if is_found(k) and p[k] != set([tpl]):
                print("conflicting values:", k, p[k], tpl)
                exit(1)
            else:
                #if len(p[k]) > 0:
                #    print("clearing:", k, p[k])
                p[k].clear()

        if not is_found(k):
            p[k].add(tpl)
        return True

def check_aliases():
    for a in alias.keys():
        if alias[alias[a]] != alias[a]:
            print("2 layers of aliases:", a, alias[a], alias[alias[a]])
            exit(1)

#print("parsing input")
for l in ls:
    d = l.split(' ')
    k = ar(d[0])
  
    if d[2] == 'at':
        # A is at 10606,13707
        (x, y) = nums(l)
        add_tuple(k, ('abs', tuple([]), (x, y)))

    elif d[3] == 'from':
        # B is +17,-161 from A
        (x, y) = nums(l)
        a = ar(d[4])

        add_tuple(k, ('rel', tuple([a]), (x, y)))
        add_tuple(ar(a), ('rel', tuple([ar(k)]), (-x, -y)))

    elif d[2] == 'between':
        # D is between E and B
        (a, b) = (ar(d[3]), ar(d[5]))

        add_tuple(k, ('btw', tuple(sorted([a, b])), ()))
        add_tuple(ar(a), ('vec', tuple([ar(b), ar(k)]), ()))
        add_tuple(ar(b), ('vec', tuple([ar(a), ar(k)]), ()))

    else:
        print("unknown rule:", l)
        exit(1)

    check_aliases()

#print("resolving relations")
changed = True
while changed:
    changed = False

    #print("------")
    check_aliases()

    for k in p.keys():
        if len(p[k]) == 0:
            print("empty p?", k)
            exit(1)

        if is_found(k):
            continue

        if ar(k) != k:
            print("aliased k in p:", k, ar(k))
            exit(1)

        for r in p[k]:
            #print("resolving", k, r)

            if r[0] == 'rel':
                a = ar(r[1][0])
                #print("  ", a, p[a])
                if is_found(a):
                    add_tuple(k, ('abs', tuple([]), (found[a][0] + r[2][0], found[a][1] + r[2][1])))
                    changed = True
                    break

            elif r[0] == 'btw':
                a = ar(r[1][0])
                b = ar(r[1][1])
                #print("  ", a, p[a])
                #print("  ", b, p[b])
                if is_found(a) and is_found(b):
                    add_tuple(k, ('abs', tuple([]), (int((found[a][0] + found[b][0]) / 2), int((found[a][1] + found[b][1]) / 2))))
                    changed = True
                    break

            elif r[0] == 'vec':
                a = ar(r[1][0])
                b = ar(r[1][1])
                #print("  ", a, p[a])
                #print("  ", b, p[b])
                if is_found(a) and is_found(b):
                    add_tuple(k, ('abs', tuple([]), (2 * found[b][0] - found[a][0], 2 * found[b][1] - found[a][1])))
                    changed = True
                    break
            else:
                print("unknown rule", k, r, p[k])
                exit(1)

        if changed:
            #print("Resolved", k, ar(k), p[ar(k)])
            break

        for r1 in p[ar(k)]:
            for r2 in p[ar(k)]:
                if r1 == r2:
                    continue
                if r1[0] == 'rel':
                    if r2[0] == 'rel':
                        (dx, dy) = (r2[2][0] - r1[2][0], r2[2][1] - r1[2][1])
                        #print("found a bridging option:", ar(k), r1, r2, (dx, dy))
                        changed = add_tuple(ar(r1[1][0]), ('rel', tuple([ar(r2[1][0])]), (dx, dy))) or \
                            add_tuple(ar(r2[1][0]), ('rel', tuple([ar(r1[1][0])]), (-dx, -dy)))
                        break
                    elif r2[0] == 'btw' or r2[0] == 'vec':
                        if ar(r1[1][0]) in r2[1]:
                            print("TADA")
                            exit(1)
                elif r1[0] == 'vec':
                    if r2[0] == 'vec':
                        if ar(r1[1][0]) == ar(r2[1][0]) and ar(r1[1][1]) != ar(r2[1][1]):
                            #print("extra alias", r1[1][1], r2[1][1])
                            update_alias(r1[1][1], r2[1][1])
                            changed = True
                            break
                        elif ar(r1[1][0]) != ar(r2[1][0]) and ar(r1[1][1]) == ar(r2[1][1]):
                            #print("extra alias", r1[1][0], r2[1][0])
                            update_alias(r1[1][0], r2[1][0])
                            changed = True
                            break

            if changed:
                break

s = set([])
c = set(['X'])

while len(c) > 0:
    k = list(c)[0]
    c.remove(k)
    s.add(k)
    for r in p[k]:
        c |= (set(r[1]) - s)

print(p[ar('SHOVEL')])
print(p[ar('X')])

from z3 import Solver, Int

ks = p.keys()
ks = s

v = { k: (Int(k + "_x"), Int(k + "_y")) for k in ks }
sys = Solver()


for k in ks:
    for r in p[k]:
        if r[0] == 'abs':
            #print(f"{k}_x = {r[2][0]}")
            #print(f"{k}_y = {r[2][1]}")
            sys.append(v[k][0] == r[2][0])
            sys.append(v[k][1] == r[2][1])
        elif r[0] == 'rel':
            #print(f"{k}_x = {r[1][0]}_x + ({r[2][0]})")
            #print(f"{k}_y = {r[1][0]}_y + ({r[2][1]})")
            sys.append(v[k][0] == v[r[1][0]][0] + r[2][0])
            sys.append(v[k][1] == v[r[1][0]][1] + r[2][1])
        elif r[0] == 'btw':
            #print(f"{k}_x = ({r[1][0]}_x + {r[1][1]}_x) / 2")
            #print(f"{k}_y = ({r[1][0]}_y + {r[1][1]}_y) / 2")
            sys.append(v[k][0] == (v[r[1][0]][0] + v[r[1][1]][0]) / 2)
            sys.append(v[k][1] == (v[r[1][0]][1] + v[r[1][1]][1]) / 2)
        elif r[0] == 'vec':
            #print(f"{k}_x = (2 * {r[1][1]}_x) - {r[1][0]}_x")
            #print(f"{k}_y = (2 * {r[1][1]}_y) - {r[1][0]}_y")
            sys.append(v[k][0] == 2 * v[r[1][1]][0] - v[r[1][0]][0])
            sys.append(v[k][1] == 2 * v[r[1][1]][1] - v[r[1][0]][1])
        else:
            print("hm?")
            exit(1)

print(sys.check())
print(sys.model())
print(v['X'][0], v['X'][1])

