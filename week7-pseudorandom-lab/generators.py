def mid_square(x):
    return int(f"{x*x:08d}"[2:6])

def lcg_step(x, a, c, m):
    return (a*x + c) % m

def cycle(seed, step):
    seen = {}
    x = seed
    i = 0
    while x not in seen:
        seen[x] = i
        x = step(x)
        i += 1
    return seen[x], i - seen[x]

x = 5735
for i in range(5):
    x = mid_square(x)
    print("Mid-square", i+1, x, x/10000)

for seed, a, c, m in [(7,5,3,16), (4,7,3,16),
                      (1,2,0,8), (3,5,1,16)]:
    step = lambda x: lcg_step(x, a, c, m)
    x = seed
    states = []
    for _ in range(10):
        x = step(x)
        states.append(x)
    print("Parameters:", seed, a, c, m)
    print("States:", states)
    print("U:", [x/m for x in states])
    print("Transient, period:", cycle(seed, step))
