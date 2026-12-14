import random
import sys

def sample(seed):
    rng = random.Random(seed)
    return [rng.random() for _ in range(5)]

a = sample(7)
b = sample(7)
c = sample(42)
print("Seed 7:", [round(x, 6) for x in a])
print("Repeat matches:", a == b)
print("Seed 42:", [round(x, 6) for x in c])
print("Different sequence:", a != c)
assert all(0 <= x < 1 for x in a + c)
print("Range check passed")
