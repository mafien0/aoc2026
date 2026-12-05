import heapq
from collections import Counter
from math import prod

DATA_FILE = "input.txt"
OFTEN_LEN = 3

with open(DATA_FILE, "r") as file:
    n_count = Counter(int(line.strip()) for line in file)


def first():
    often = heapq.nlargest(OFTEN_LEN, n_count.items(), key=lambda x: x[1])
    return prod(n for n, _ in often)


def second():
    often = heapq.nsmallest(OFTEN_LEN, n_count.items(), key=lambda x: x[1])
    return prod(n for n, _ in often)


print(f"First: {first()}")
print(f"Second: {second()}")
