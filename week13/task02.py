def pay(n):
    if n == 0:
        return 1
    if n < 0:
        return 0
    return pay(n - 1) + pay(n - 2) + pay(n - 5)


def pay_memo(n, d):
    if n == 0:
        return 1
    if n < 0:
        return 0
    if n not in d:
        d[n] = pay_memo(n - 1, d) + pay_memo(n - 2, d) + pay_memo(n - 5, d)
    return d[n]


print(pay(4), pay(5), pay(10))
print(pay_memo(100, {}))
