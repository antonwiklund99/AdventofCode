#!/usr/bin/pypy3
from collections import defaultdict

a = []
with open("data/data1", "r") as f:
  for l in f:
    a.append(int(l.strip()))

d = defaultdict(int)
for e in a:
    d[e] += 1
a = sorted(d.keys(), key=lambda x:d[x])

print(a[-1]*a[-2]*a[-3])
print(a[0]*a[1]*a[2])
