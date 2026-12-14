import random
import math
from collections import Counter
from statistics import mean

def category(u):
    if u < 0.25:
        return "Fast"
    if u < 0.85:
        return "Normal"
    return "Slow"

values = [0.05, 0.28, 0.81, 0.94, 0.52]
print("Manual:", [category(u) for u in values])
print("Exponential example:", -math.log1p(-0.7)/0.5)

n = 10000
failure_rng = random.Random(101)
route_rng = random.Random(102)
time_rng = random.Random(103)
defects = [int(failure_rng.random() < 0.08)
           for _ in range(n)]
routes = Counter(category(route_rng.random())
                 for _ in range(n))
times = [-math.log1p(-time_rng.random())/0.5
         for _ in range(n)]
print("Defect proportion:", mean(defects))
print("Category proportions:",
      {k: v/n for k,v in sorted(routes.items())})
print("Mean time (minutes):", round(mean(times), 4))
