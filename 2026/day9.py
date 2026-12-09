#!/usr/bin/pypy3
from collections import deque, defaultdict

a = []
with open("data/data9", "r") as f:
  for l in f:
    a.append(list(l.strip()))

def print_a():
    for s in a:
        print("".join(s))

# Part 1
done = False
while not done:
    done = True
    for i in range(len(a)):
        for j in range(len(a[i])):
            if a[i][j] == ".":
                c = []
                fc = []
                if i > 0 and (a[i-1][j] == "|" or a[i-1][j] == "F" or a[i-1][j] == "7" or a[i-1][j] == "."):
                    c.append((-1,0))
                    if a[i-1][j] != ".":
                        fc.append((-1,0))
                if i < len(a) - 1 and (a[i+1][j] == "|" or a[i+1][j] == "L" or a[i+1][j] == "J" or a[i+1][j] == "."):
                    c.append((1,0))
                    if a[i+1][j] != ".":
                        fc.append((1,0))
                if j > 0 and (a[i][j-1] == "-" or a[i][j-1] == "F" or a[i][j-1] == "L" or a[i][j-1] == "."):
                    c.append((0,-1))
                    if a[i][j-1] != ".":
                        fc.append((0,-1))
                if j < len(a[i]) - 1 and (a[i][j+1] == "-" or a[i][j+1] == "7" or a[i][j+1] == "J" or a[i][j+1] == "."):
                    c.append((0,1))
                    if a[i][j+1] != ".":
                        fc.append((0,1))
                if len(fc) == 2:
                    c = fc
                if len(c) != 2:
                    continue
                done = False
                if (-1,0) in c and (1,0) in c:
                    a[i][j] = "|"
                elif (0,-1) in c and (0,1) in c:
                    a[i][j] = "-"
                elif (1,0) in c and (0,1) in c:
                    a[i][j] = "F"
                elif (1,0) in c and (0,-1) in c:
                    a[i][j] = "7"
                elif (-1,0) in c and (0,1) in c:
                    a[i][j] = "L"
                elif (-1,0) in c and (0,-1) in c:
                    a[i][j] = "J"
                else:
                    assert 0

res = 0
for i in range(len(a)):
    for j in range(len(a[i])):
        if a[i][j] == "|":
            c = 2
        elif a[i][j] == "-":
            c = 3
        elif a[i][j] == "F":
            c = 5
        elif a[i][j] == "7":
            c = 7
        elif a[i][j] == "L":
            c = 11
        elif a[i][j] == "J":
            c = 13
        else:
            continue
        res += c * (1 + i + j*1000)
print(res)

# ----------------------
# Part 2
# ----------------------
# Divide grid into areas of empty squares
areas = []
entry_points = []
for i in range(len(a)):
    for j in range(len(a[i])):
        if a[i][j] != "." or any([(i,j) in area for area in areas]):
            continue
        entry = []
        reachable = set([(i,j)])
        q = deque([(i,j)])
        while len(q) > 0:
            (hi,hj) = q.popleft()
            for (di,dj) in [(1,0), (-1,0), (0,1), (0,-1)]:
                if 0 <= hi+di < len(a) and 0 <= hj+dj < len(a[i]) and (hi+di,hj+dj) not in reachable:
                    assert not (di == 0 and dj == 0)
                    if a[hi+di][hj+dj] == ".":
                        reachable.add((hi+di,hj+dj))
                        q.append((hi+di,hj+dj))
                    elif a[hi+di][hj+dj] == "-" and dj != 0:
                        entry.append(((hi+di,hj+dj),(-di,-dj)))
                    elif a[hi+di][hj+dj] == "|" and di != 0:
                        entry.append(((hi+di,hj+dj),(-di,-dj)))
                    elif a[hi+di][hj+dj] == "F" and ((di,dj) == (0,-1) or ((di,dj) == (-1,0))):
                        entry.append(((hi+di,hj+dj),(-di,-dj)))
                    elif a[hi+di][hj+dj] == "7" and ((di,dj) == (0,1) or ((di,dj) == (-1,0))):
                        entry.append(((hi+di,hj+dj),(-di,-dj)))
                    elif a[hi+di][hj+dj] == "L" and ((di,dj) == (0,-1) or ((di,dj) == (1,0))):
                        entry.append(((hi+di,hj+dj),(-di,-dj)))
                    elif a[hi+di][hj+dj] == "J" and ((di,dj) == (0,1) or ((di,dj) == (1,0))):
                        entry.append(((hi+di,hj+dj),(-di,-dj)))
        assert len(entry) % 2 == 0
        entry_points.append(entry)
        areas.append(reachable)

cord_to_area = {}
for (i,area) in enumerate(areas):
    for c in area:
        cord_to_area[c] = i

def possible_dirs(c):
    if c == "-":
        return [(0,1),(0,-1)]
    elif c == "|":
        return [(1,0),(-1,0)]
    elif c == "F":
        return [(1,0),(0,1)]
    elif c == "7":
        return [(1,0),(0,-1)]
    elif c == "L":
        return [(-1,0),(0,1)]
    elif c == "J":
        return [(-1,0),(0,-1)]
    assert 0


def get_ends(h):
    (i,j) = h
    ret = []
    for (di,dj) in possible_dirs(a[i][j]):
        if (i+di,j+dj) not in seen:
            if a[i+di][j+dj] != ".":
                seen.add((i+di,j+dj))
                ret += get_ends((i+di,j+dj))
            else:
                ret += [((i,j),(di,dj))]
    return ret

# Find links between endpoints in areas
seen = set()
links = {}
for i in range(len(a)):
    for j in range(len(a[i])):
        if (i,j) not in seen and a[i][j] != "." and a[i][j] != "#":
            seen.add((i,j))
            ends = get_ends((i,j))
            assert len(ends) == 2
            links[ends[0]] = ends[1]
            links[ends[1]] = ends[0]


def possible_chars(h, d):
    (i,j) = h
    (di,dj) = d
    c = []
    if i > 0 and (a[i-1][j] == "|" or a[i-1][j] == "F" or a[i-1][j] == "7"):
        c.append((-1,0))
    if i < len(a) - 1 and (a[i+1][j] == "|" or a[i+1][j] == "L" or a[i+1][j] == "J"):
        c.append((1,0))
    if j > 0 and (a[i][j-1] == "-" or a[i][j-1] == "F" or a[i][j-1] == "L"):
        c.append((0,-1))
    if j < len(a[i]) - 1 and (a[i][j+1] == "-" or a[i][j+1] == "7" or a[i][j+1] == "J"):
        c.append((0,1))
    assert (-di,-dj) in c
    if len(c) == 2:
        # print(f"fixed: {c}")
        if (-1,0) in c and (1,0) in c:
            return ["|"]
        elif (0,-1) in c and (0,1) in c:
            return [ "-"]
        elif (1,0) in c and (0,1) in c:
            return [ "F"]
        elif (1,0) in c and (0,-1) in c:
            return [ "7"]
        elif (-1,0) in c and (0,1) in c:
            return [ "L"]
        elif (-1,0) in c and (0,-1) in c:
            return [ "J"]
        else:
            assert 0
    else:
        assert len(c) == 1
        ret = []
        if d == (1,0):
            if i+1 < len(a) and a[i+1][j] == ".":
                ret.append("|")
            if j+1 < len(a[i]) and a[i][j+1] == ".":
                ret.append("L")     
            if j-1 >= 0 and a[i][j-1] == ".":
                ret.append("J")     
        elif d == (-1,0):
            if i-1 >= 0 and a[i-1][j] == ".":
                ret.append("|")
            if j+1 < len(a[i]) and a[i][j+1] == ".":
                ret.append("F")     
            if j-1 >= 0 and a[i][j-1] == ".":
                ret.append("7")     
        elif d == (0,1):
            if j+1 < len(a[i]) and a[i][j+1] == ".":
                ret.append("-")
            if i+1 < len(a) and a[i+1][j] == ".":
                ret.append("7")     
            if i-1 >= 0 and a[i-1][j] == ".":
                ret.append("J")     
        elif d == (0,-1):
            if j-1 >= 0 and a[i][j-1] == ".":
                ret.append("-")
            if i+1 < len(a) and a[i+1][j] == ".":
                ret.append("F")     
            if i-1 >= 0 and a[i-1][j] == ".":
                ret.append("L")     
        return ret


def find_area_solutions(h, d, start, rem_ends, rem_empty):
    (i,j) = h
    for c in possible_chars(h, d):
        a[i][j] = c
        for (di,dj) in possible_dirs(c):
            n = (i+di,j+dj)
            k = (n,(-di,-dj))
            if k in rem_ends:
                pairs.append((start, k))
                rem_ends.remove(k)
                if len(rem_ends) == 0:
                    if rem_empty == 0:
                        sol_k = frozenset(pairs)
                        if sol_k not in sols:
                            sols[sol_k] = {cell: a[cell[0]][cell[1]] for cell in area}
                else:
                    t = min(rem_ends)
                    ((ni,nj),(dni,dnj)) = t
                    first = (ni+dni,nj+dnj)
                    if first not in seen and rem_empty > 0:
                        rem_ends.remove(t)
                        seen.add(first)
                        find_area_solutions(first, (dni,dnj), t, rem_ends, rem_empty - 1)
                        seen.remove(first)
                        rem_ends.add(t)
                rem_ends.add(k)
                pairs.pop()
            elif a[n[0]][n[1]] == "." and n not in seen:
                seen.add(n)
                find_area_solutions(n, (di,dj), start, rem_ends, rem_empty - 1)
                seen.remove(n)
        a[i][j] = "."

# Find all possible pairings of endpoints in each area
all_sols = []
for i in range(len(areas)):
    area = areas[i]
    ends = set(entry_points[i])
    sols = {}
    seen = set()
    pairs = []
    if ends:
        t = min(ends)
        ((ni,nj),(dni,dnj)) = t
        first = (ni+dni,nj+dnj)
        seen.add(first)
        find_area_solutions(first, (dni,dnj), t, ends - {t}, len(area) - 1)
    assert sols
    all_sols.append(list(sols.items()))


def is_loop(x, y):
    cur = links[x]
    while True:
        if cur == y:
            return True
        if cur not in connections:
            return False
        cur = links[connections[cur]]

def combine(idx, cnt):
    if idx == len(areas):
        return True
    for (pairs, filling) in all_sols[idx]:
        added = []
        failed = False
        l = cnt
        for (x, y) in pairs:
            l += 1
            if is_loop(x, y) and l != len(links):
                failed = True
                break
            connections[x] = y
            connections[y] = x
            added.append((x, y))
        if not failed and combine(idx + 1, l):
            for (ci, cj), ch in filling.items():
                a[ci][cj] = ch
            return True
        for (x, y) in added:
            connections.pop(x)
            connections.pop(y)
    return False

# Combine pairings of endpoints until looped
connections = {}
combine(0, len(links) // 2)

res = 0
for i in range(len(a)):
    for j in range(len(a[i])):
        if a[i][j] == "|":
            c = 2
        elif a[i][j] == "-":
            c = 3
        elif a[i][j] == "F":
            c = 5
        elif a[i][j] == "7":
            c = 7
        elif a[i][j] == "L":
            c = 11
        elif a[i][j] == "J":
            c = 13
        else:
            continue
        res += c * (1 + i + j*1000)
print(res)
