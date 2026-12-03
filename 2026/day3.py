#!/usr/bin/pypy3

a = []
with open("data/data3", "r") as f:
  for l in f:
    a.append(l.strip())

# Part 1
res = 0
for i in range(len(a)):
    for j in range(len(a[i])):
        if a[i][j] != "#":
            continue
        for k in range(1, len(a[i]) - j):
            if j+k >= len(a[i]) or i+k >= len(a):
                continue
            if a[i][j + k] == "#" and a[i + k][j + k] == "#" and a[i + k][j] == "#":
                res += 1
print(res)

# Part 2
res = 0
for i in range(len(a)):
    for j in range(len(a[i])):
        if a[i][j] != "#":
            continue
        for k in range(1, len(a[i]) - j):
            for u in range(0, len(a) - i):
                if i + u >= len(a) or j + k >= len(a[i]) or i + u + k >= len(a) or j + k - u >= len(a[i]) or i + k >= len(a) or j - u >= len(a[i]) or j + k - u < 0 or j - u < 0:
                    continue
                if a[i + u][j + k] == "#" and a[i + u + k][j + k - u] == "#" and a[i + k][j - u] == "#":
                    res += 1

print(res)
