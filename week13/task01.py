import time


def stairs(n):
    if n == 1 or n == 2:
        return n
    return stairs(n - 1) + stairs(n - 2)


def stairs_memo(n, d):
    if n not in d:
        d[n] = stairs_memo(n - 1, d) + stairs_memo(n - 2, d)
    return d[n]


print(stairs(5), stairs(10))
d = {1: 1, 2: 2}
print(stairs_memo(6, d))
print(d)
start = time.time()
result = stairs(35)
elapsed = time.time() - start
print(f"stairs(35) = {result} ({elapsed:.8f} s)")
start = time.time()
result = stairs_memo(35, {1: 1, 2: 2})
elapsed = time.time() - start
print(f"stairs_memo(35) = {result} ({elapsed:.8f} s)")
print(stairs_memo(80, {1: 1, 2: 2}))
