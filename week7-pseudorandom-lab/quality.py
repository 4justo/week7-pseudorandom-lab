import random
import math
import statistics as st
import csv

n = 1000
rng = random.Random(42)
modern = [rng.random() for _ in range(n)]
x = 7
lcg = []
for _ in range(n):
    x = (5*x + 3) % 16
    lcg.append(x/16)
pattern = [(i % 10 + 0.5)/10 for i in range(n)]

for name, u in [("python", modern), ("lcg", lcg),
                ("pattern", pattern)]:
    counts = [0]*10
    for v in u:
        counts[int(v*10)] += 1
    e = len(u)/10
    chi = sum((o-e)**2/e for o in counts)
    ordered = sorted(u)
    ks = max(max((i+1)/n-v, v-i/n)
             for i, v in enumerate(ordered))
    r1 = st.correlation(u[:-1], u[1:])
    r2 = st.correlation(u[:-2], u[2:])
    signs = [v >= 0.5 for v in u]
    runs = 1 + sum(a != b for a,b in
                   zip(signs, signs[1:]))
    print(name, counts)
    print(f"chi={chi:.3f} KS={ks:.3f} "
          f"r1={r1:.3f} r2={r2:.3f} runs={runs}")
    for i, count in enumerate(counts):
        print(f"{i/10:.1f}: " + "#"*(count//5))
    with open(name+"_pairs.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["U_n", "U_next"])
        writer.writerows(zip(u[:-1], u[1:]))
