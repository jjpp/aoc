#!/usr/bin/python3

# this does both parts

import sys
import re
from collections import Counter

ls = [l.strip() for l in sys.stdin]

c = 0

def try_length(l, code):
    cs = []
    for i in range(int((len(code) + l - 1) / l)):
        cs.append(code[i * l:(i + 1)*l])

    # print(l, code, cs)
    for i in range(l):
        counts = Counter([ chunk[i] for chunk in cs if i < len(chunk)])
        del(counts['?'])
        if len(counts.keys()) > 1:
            return False
    return True

for code in ls:

    for i in range(len(code)):
        if try_length(i + 1, code):
            c += i + 1
            break

print(c)

full_code = "".join(ls)
for i in range(len(full_code)):
    if try_length(i + 1, full_code):
        print(i + 1)
        break;


