#!/usr/bin/python3

import sys
import re

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

w = list('fbgdceah')

def scramble(s):
    def rotate(i):
        i = (len(s) + (i % len(s))) % len(s)
        return s[i:] + s[0:i]


    for l in reversed(ls):
        if l.startswith("swap position"):
            [x, y] = nums(l)
            s[x], s[y] = s[y], s[x]
        elif l.startswith("swap letter"):
            [_, _, x_, _, _, y_] = l.split(' ')
            x = s.index(x_)
            y = s.index(y_)
            s[x], s[y] = s[y], s[x]
        elif l.startswith("rotate based"):
            x_ = l.split(' ')[6]
            x = { 1: 1, 3: 2, 5: 3, 7: 4, 2: 6, 4: 7, 6: 0, 0: 1 }[s.index(x_)]
            s = rotate(x)

            # 0 1 1
            # 1 3 2
            # 2 5 3
            # 3 7 4
            # 4 2 6
            # 5 4 7
            # 6 6 0
            # 7 0 1

        elif l.startswith("rotate"):
            [_, d, x_, _] = l.split(' ')
            x = int(x_) * (-1 if d == 'left' else 1)
            s = rotate(x)
        elif l.startswith("reverse"):
            [x, y] = nums(l)
            s[x:y+1] = reversed(s[x:y+1])
        elif l.startswith("move"):
            [y, x] = nums(l)
            t = s[x]
            s = s[0:x] + s[x+1:]
            s = s[0:y] + [t] + s[y:]
        else:
            print("Unknown instruction:", l)
            exit(1)

        #print(l)
        #print(s)
    return s

print("".join(scramble(w)))

