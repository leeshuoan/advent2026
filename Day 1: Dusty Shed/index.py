import math
from collections import Counter

with open("./input", "r", encoding="utf-8") as f:
    input = f.read()

nums = [line for line in input.splitlines() if input.strip()]


def mostFrequent(nums):
    counts = Counter(nums)
    return sorted(counts.items(), key=lambda x: x[1], reverse=True)


top3 = mostFrequent(nums)[:3]
print(math.prod(int(k) for k, _ in top3))

bot3 = mostFrequent(nums)[-3:]
print(math.prod(int(k) for k, _ in bot3))
