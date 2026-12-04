#!/usr/bin/pypy3

a = []
with open("data/data4", "r") as f:
  for l in f:
    a.append(l.strip())

def best(e):
    for i in range(1, len(e)+1):
        found = True
        for j in range(0, i):
            c = e[j]
            k = j
            while k < len(e):
                if c == "?":
                    c = e[k]
                if e[k] != "?" and e[k] != c:
                    found = False
                    break
                k += i
            if not found:
                break
        if found:
            return i
    assert 0

# Part 1
res = 0
for (i,e) in enumerate(a):
    res += best(e)
print(res)

# Part 2
print(best("".join(a)))
