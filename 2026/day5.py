#!/usr/bin/pypy3

import sys
sys.setrecursionlimit(10000)

global a
with open("data/data5", "r") as f:
    a  = [x.strip()[1:-1] for x in f.read().split(' ')]

# Part 1
def rec1(i, n):
    if i == 3:
        return set([n])

    ret = set([n])
    for s in a:
        if s == "oct":
            ret = ret.union(rec1(i+1, int(oct(n)[2:])))
        elif s == "bksp":
            if len(str(n)) > 1:
                ret = ret.union(rec1(i+1, int(str(n)[:-1])))
            else:
                ret = ret.union(rec1(i+1, 0))
        elif s[0] == "*":
            ret = ret.union(rec1(i+1, n * int(s[1:])))
        elif s[0] == "/":
            ret = ret.union(rec1(i+1, n // int(s[1:])))
        elif "->" in s:
            [_a,_b] = s.split("->")
            ret = ret.union(rec1(i+1, int(str(n).replace(_a, _b))))
        else:
            if n != 0:
                ret = ret.union(rec1(i+1, int(str(n) + s)))
            else:
                ret = ret.union(rec1(i+1, int(s)))
    
    return ret

print(sum(rec1(0, 0)))

# Part 2
seen = set()
def rec2(i, n):
    if n > 9999  or n in seen:
        return
    seen.add(n)
    for s in a:
        if s == "oct":
            rec2(i+1, int(oct(n)[2:]))
        elif s == "bksp":
            if len(str(n)) > 1:
                rec2(i+1, int(str(n)[:-1]))
            else:
                rec2(i+1, 0)
        elif s[0] == "*":
            rec2(i+1, n * int(s[1:]))
        elif s[0] == "/":
            rec2(i+1, n // int(s[1:]))
        elif "->" in s:
            [_a,_b] = s.split("->")
            rec2(i+1, int(str(n).replace(_a, _b)))
        else:
            if n != 0:
                rec2(i+1, int(str(n) + s))
            else:
                rec2(i+1, int(s))

rec2(0, 0)
print(sum(seen))
