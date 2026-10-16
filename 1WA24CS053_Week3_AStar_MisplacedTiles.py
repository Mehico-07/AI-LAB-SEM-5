from heapq import *

start = (2, 8, 3, 1, 6, 4, 7, 0, 5)
goal = (1, 2, 3, 8, 0, 4, 7, 6, 5)


def h(s):
    return sum(s[i] != goal[i] and s[i] != 0 for i in range(9))


def astar():
    q = [(h(start), 0, start, [])]
    seen = set()
    while q:
        f, g, s, path = heappop(q)
        if s in seen:
            continue
        seen.add(s)
        path = path + [s]
        if s == goal:
            for p in path:
                print(p[:3], p[3:6], p[6:])
            return
        z = s.index(0)
        for d in [-3, 3, -1, 1]:
            n = z + d
            if 0 <= n < 9 and not (d == -1 and z % 3 == 0 or d == 1 and z % 3 == 2):
                t = list(s)
                t[z], t[n] = t[n], t[z]
                t = tuple(t)
                if t not in seen:
                    heappush(q, (g + 1 + h(t), g + 1, t, path))


astar()
