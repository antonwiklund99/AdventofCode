#!/usr/bin/pypy3
from collections import defaultdict

a = []
with open("data/data6", "r") as f:
  for l in f:
    a.append(l.strip())

d = defaultdict(set)
for e in a:
    [i,s] = e.split("-")
    n = int(i)
    ns = [int(x) for x in s.split(",")]
    for i in ns:
        d[int(n)].add(i)
        d[i].add(int(n))

# Part 1
corners = []
for i in d.keys():
    if len(d[i]) == 2:
        corners.append(i)
grid = defaultdict(int)
h = (0,0,corners[0])
grid[(0,0)] = corners[0]
(di,dj) = (0,1)
seen = set([corners[0]])
done = False
while not done:
    (i,j,e) = h
    done = True
    for k in d[e]:
        if k not in seen and len(d[k]) <= 3:
            h = (i+di,j+dj,k)
            grid[(i+di,j+dj)] = k
            seen.add(k)
            done = False
            break
    if len(d[h[2]]) == 2:
        (di,dj) = (dj,-di)


i_max = max([k[0] if grid[k] != 0 else -1 for k in grid.keys()])
j_max = max([k[1] if grid[k] != 0 else -1 for k in grid.keys()])

for i in range(1, (i_max)):
    for j in range(1, (j_max)):
        e1 = grid[(i,j-1)] 
        e2 = grid[(i-1,j)]
        c = d[e1] & d[e2]
        for e in c:
            if e in seen:
                c = c - {e}
        assert len(c) == 1
        k = list(c)[0]
        grid[(i,j)] = k
        seen.add(k)

print(grid[(i_max//2,j_max//2)])

# Part 2
for i in range(0, (i_max+1)):
    for j in range(0, (j_max+1)):
        if grid[(i,j)] == 1:
            id1 = (i,j)
        if grid[(i,j)] == 2:
            id2 = (i,j)
        if grid[(i,j)] == 3:
            id3 = (i,j)

di = 47 - id1[0]
dj = 30 - id1[1]
grid_shift = defaultdict(int)
for (i,j) in grid.keys():
    n = (i+di,j+dj)
    grid_shift[n] = grid[(i,j)]

i_max = max([k[0] if grid_shift[k] != 0 else -1 for k in grid_shift.keys()])
j_max = max([k[1] if grid_shift[k] != 0 else -1 for k in grid_shift.keys()])
for i in range(0, (i_max+1)):
    for j in range(0, (j_max+1)):
        if grid_shift[(i,j)] == 2026:
            print(f"{i},{j}")
