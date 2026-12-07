import re
from z3 import *

a = []
with open("data/data7", "r") as f:
  for l in f:
    a.append(l.strip())

# Part 1
d = {}
d_lines = {}

for s in a:
    d_lines[s.split(" ")[0]] = s

def rec(e):
    m = re.match(r"(\w+) is at (\d+),(\d+)", e)
    if m:
        d[m.group(1)] = (int(m.group(2)),int(m.group(3)))
        return d[m.group(1)]
    m = re.match(r"(\w+) is (\+|\-)(\d+),(\+|\-)(\d+) from (\w+)", e)
    if m:
        dx = int(m.group(2) + m.group(3))
        dy = int(m.group(4) + m.group(5))
        if m.group(6) not in d:
            rec(d_lines[m.group(6)])
        d[m.group(1)] = (d[m.group(6)][0] + dx, d[m.group(6)][1] + dy)
        return d[m.group(1)]
    m = re.match(r"(\w+) is between (\w+) and (\w+)", e)
    if m:
        if m.group(2) not in d:
            rec(d_lines[m.group(2)])
        if m.group(3) not in d:
            rec(d_lines[m.group(3)])
        x = (d[m.group(2)][0] + d[m.group(3)][0]) // 2
        y = (d[m.group(2)][1] + d[m.group(3)][1]) // 2
        d[m.group(1)] = (x,y)
        return d[m.group(1)]

print(rec(d_lines["SHOVEL"]))

# Part 2
def point(n):
    return (Real(f"{n}_x"), Real(f"{n}_y"))

s = Solver()
for e in a:
    m = re.match(r"(\w+) is at (\d+),(\d+)", e)
    if m:
        p = point(m.group(1))
        s.add(p[0] == int(m.group(2)), p[1] == int(m.group(3)))
        continue
    m = re.match(r"(\w+) is (\+|\-)(\d+),(\+|\-)(\d+) from (\w+)", e)
    if m:
        p0 = point(m.group(1))
        p1 = point(m.group(6))
        dx = int(m.group(2) + m.group(3))
        dy = int(m.group(4) + m.group(5))
        s.add(p0[0] == p1[0] + dx, p0[1] == p1[1] + dy)
        continue
    m = re.match(r"(\w+) is between (\w+) and (\w+)", e)
    if m:
        p0 = point(m.group(1))
        p1 = point(m.group(2))
        p2 = point(m.group(3))
        s.add(p0[0] == (p1[0] + p2[0]) / 2, p0[1] == (p1[1] + p2[1]) / 2)

if s.check() == sat: 
    m = s.model()
    p = point("X")
    print((m.eval(p[0]), m.eval(p[1])))
