import random
import math

def cost(s):
    return sum(s[i] == s[j] or abs(s[i] - s[j]) == j - i
               for i in range(8) for j in range(i + 1, 8))

s = [random.randrange(8) for _ in range(8)]
T = 100

while T > 0.1 and cost(s) != 0:
    t = s[:]
    i = random.randrange(8)
    t[i] = random.randrange(8)
    d = cost(s) - cost(t)

    if d > 0 or random.random() < math.exp(d / T):
        s = t

    T *= 0.99

print("Board:", s)
print("Conflicts:", cost(s))
