#!/usr/bin/pypy3
from collections import defaultdict
from utils import index_where

with open("data/data2", "r") as f:
  s = f.read().strip()

# Part 1
res = 0
p = "roygbv"
i = 0
for c in s:
    j = index_where(p, lambda x:x==c)
    if j == i:
        res += len(p)
    elif j > i:
        res += j - i
    else:
        res += j + len(p) - i
    i = j
print(res)

# Part 2
d = defaultdict(int)
for c in s:
    j = index_where(p, lambda x:x==c)
    d[j] += 1

def rec(i, rem, init=0):
    ret = 0
    for j in rem:
        if j == i:
            x = len(p)
        elif j > i:
            x = j - i
        else:
            x = j + len(p) - i
        ret = max(ret, x + rec(j, rem - {j}))
    return ret if init else ret + (d[i] - 1) * len(p)

print(rec(0, set(d.keys()), init=1))
