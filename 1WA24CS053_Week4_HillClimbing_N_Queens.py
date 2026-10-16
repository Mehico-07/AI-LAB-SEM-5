from itertools import combinations


def cost(s):
    return sum(s[i] == s[j] or abs(s[i] - s[j]) == j - i for i, j in combinations(range(4), 2))


s = [3, 1, 2, 0]

while cost(s) > 0:
    best = s[:]
    for i, j in combinations(range(4), 2):
        t = s[:]
        t[i], t[j] = t[j], t[i]
        if cost(t) < cost(best):
            best = t
    if cost(best) >= cost(s):
        break
    s = best
    print(s, "Cost =", cost(s))

print("Final:", s, "Cost =", cost(s))
