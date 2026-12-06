from collections import Counter
from re import L

with open("input", "r", encoding="utf-8") as f:
    input = f.read().splitlines()[0]

order = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def findDistanceTravelled(order, input):
    res = 0
    prev = 1

    for i in input:
        next = order[i]
        if next <= prev:
            res += 6 - prev + next
        else:
            res += next - prev
        prev = next

    return res


def getLongestDistance(order, input):
    res = 0
    counts = Counter(input)
    incre = 5
    for i in "rvbgyo":
        if counts[i]:
            res += incre if i != "r" else 6
            res += (counts[i] - 1) * 6
            incre = 5
        else:
            incre -= 1
    return res


print(findDistanceTravelled(order, "roygbv"))
print(findDistanceTravelled(order, "vbgyor"))
print(findDistanceTravelled(order, "vvvvvv"))
print(findDistanceTravelled(order, input))

print(getLongestDistance(order, "vrvbvg"))
print(getLongestDistance(order, "groovyyoyo"))
print(getLongestDistance(order, "roygbvroygbvroygbv"))
print(getLongestDistance(order, input))
