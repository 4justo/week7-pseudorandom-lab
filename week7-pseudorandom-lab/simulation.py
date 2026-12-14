import random
import math
from statistics import mean

def weather(seed, n=10000):
    rng = random.Random(seed)
    sunny = True
    count = 0
    for _ in range(n):
        p = 0.8 if sunny else 0.4
        sunny = rng.random() < p
        count += sunny
    return count/n

def queue(arr_seed, svc_seed, mu=8, n=10000):
    arrivals = random.Random(arr_seed)
    services = random.Random(svc_seed)
    clock = departure = 0.0
    waits = []
    for i in range(n):
        clock += -math.log1p(-arrivals.random())/5
        duration = -math.log1p(-services.random())/mu
        start = max(clock, departure)
        departure = start + duration
        if i >= 1000:  # discard first 1000 customers
            waits.append((start-clock)*60)
    return mean(waits)

for r in range(5):
    a, s = 1000+2*r, 1001+2*r
    w8 = queue(a, s, 8)
    w10 = queue(a, s, 10)
    print(f"Rep {r+1}: seeds {a},{s}; "
          f"Sunny={weather(2000+r):.4f}; "
          f"Wq8={w8:.2f}; Wq10={w10:.2f}")
print("Repeated seeds match:", queue(1000,1001)
      == queue(1000,1001))
