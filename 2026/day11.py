#!/usr/bin/pypy3
import re

lines = []
with open("data/data11", "r") as f:
  for l in f:
    lines.append(l.strip())

# Part 1
acc = 2026
for (i,e) in enumerate(lines):
    m = re.match(r"acc = (-?\d+|acc)+ (-|\+) (-?\d+|acc)( if acc (<|>) (-?\d+))?", e)
    assert m
    if m.group(4):
        if m.group(5) == "<":
            if acc >= int(m.group(6)):
                continue
        else:
            if acc <= int(m.group(6)):
                continue
    if m.group(1) == "acc":
        a = acc
    else:
        a = int(m.group(1))
    if m.group(3) == "acc":
        b = acc
    else:
        b = int(m.group(3))
    if m.group(2) == "+":
        acc = a + b
    else:
        acc = a - b
print(acc)

# Part 2
accs = [(2026,2026)]
for (idx,e) in enumerate(reversed(lines)):
    m = re.match(r"acc = (-?\d+|acc)+ (-|\+) (-?\d+|acc)( if acc (<|>) (-?\d+))?", e)
    assert m
    new_accs = []
    for (start,end) in accs:
        if m.group(1) == "acc":
            # acc positive move other to lhs
            if m.group(2) == "+":
                new_start = start - int(m.group(3))
                new_end = end - int(m.group(3))
            else:
                new_start = start + int(m.group(3))
                new_end = end + int(m.group(3))
        elif m.group(2) == "-":
            # acc negative move acc to lhs
            new_start = int(m.group(1)) - end
            new_end = int(m.group(1)) - start
        else:
            # acc positive move other to lhs
            if m.group(2) == "+":
                new_start = start - int(m.group(1))
                new_end = end - int(m.group(1))
            else:
                new_start = start + int(m.group(1))
                new_end = end + int(m.group(1))

        if not m.group(4):
            new_accs.append((new_start,new_end))
        else:
            c = int(m.group(6))
            if m.group(5) == "<":
                if new_start < c:
                    new_accs.append((new_start, min(new_end, c-1)))
                if end >= c:
                    new_accs.append((max(c, start), end))
            else:
                if new_end > c:
                    new_accs.append((max(c+1,new_start), new_end))
                if start <= c:
                    new_accs.append((start, min(c, end)))

    # Merge new ranges
    new_accs.sort()
    accs = []
    current_start = new_accs[0][0]
    current_end = new_accs[0][1]
    for (start, end) in new_accs:
        if start > current_end + 1:
            accs.append((current_start,current_end))
            current_start = start
            current_end = end
        else:
            current_end = max(current_end, end)
    accs.append((current_start, current_end))

res = 0
for (start,end) in accs:
    res += end - start + 1
print(res)
