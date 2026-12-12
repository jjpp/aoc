#!/usr/bin/python3

import sys
import re
import math

ls = [l.strip() for l in sys.stdin]

def nums(l):
    return list(map(int, re.findall("-?\\d+", l)))

seed = ls[0].split(' ')[1]
start = nums(ls[1])[0]
length = nums(ls[2])[0]

# original first part
#data = seed
#i = 0
#while len(data) < start + length:
#    print(i, 2*i, data, len(data),  "".join(reversed(data[i:2*i+1])))
#    print(list(reversed(range(i, 2 * i + 1))))
#    data += "".join(reversed(data[i:2*i+1]))
#    i += 1
#
#print(data[start - 1:start + length - 1])
#
#start += 100000000000000

# 1 2 3 4 5 6 7 8  1  3 2  5 4 3  7 6 5 4  1 8 7 6 5  2 3 1 8 7 6  4 5 2 3 1 8 7
# 0 1 2 3 4 5 6 7  0  2 1  4 3 2  6 5 4 3  0 7 6 5 4  1 2 0 7 6 5  3 4 1 2 0 7 6
# 0 1 2 3 4 5 6 7  0  2 1  4 3 2  6 5 4 3  8 7 6 5 4  10 9 8 7 6 5  12 11 10 9 8 7 6  14 13 12 11 10 9 8 7
# (  8:  0,   0,   1)
# (  9:  1,   2,   2)
# ( 11:  2,   4,   3)
# ( 14:  3,   6,   4)
# ( 18:  4,   8,   5)
# ( 23:  5,  10,   6)
# ( 29:  6,  12,   7)
# ( 36:  7,  14,   8)

# 100 000 000 000 000
# T(n) = n * (n - 1) / 2

def T(n):
    return int(n * (n - 1) / 2)

def seedpos(p):
    while p >= len(seed):
            n = int((math.sqrt(8 * (p - len(seed)) + 1) - 1) / 2)
            p = 2*n - (p - len(seed) - T(n + 1))
    return p

def password(seed, start, length):
    return "".join([seed[seedpos(p)] for p in range(start - 1, start + length - 1)])

print(password(seed, start, length))
print(password(seed, start + 100000000000000, length))

