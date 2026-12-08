#!/usr/bin/pypy3

a = []
with open("data/data8", "r") as f:
  for l in f:
    a.append(l.strip())

seed = a[0].split(":")[1].strip()
start = int(a[1].split(":")[1].strip())
length = int(a[2].split(":")[1].strip())

# Part 1
i = 0
s = seed
while len(s) < start + length:
    s += s[i:i+(i+1)][::-1]
    i += 1
print(s[start-1:start+length-1])

# Part 2
start += 100000000000000
last_i = 0
len_s = len(seed)
while len_s < start + length:
    len_s += (last_i+1)
    last_i += 1

res = ""
for pass_idx in range(length):
    idx = start + pass_idx - 1
    l = len_s
    i = last_i
    while idx >= len(seed) and i >= 0:
        if idx >= l - i:
            idx = (i-1) + (l-idx-1)
        l -= i
        i -= 1
    assert i >= 0
    res += seed[idx]
print(res)
