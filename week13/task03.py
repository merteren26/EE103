def product(L):
    if L == []:
        return 1
    return L[0] * product(L[1:])


def count_above(L, limit):
    if L == []:
        return 0
    if L[0] > limit:
        return 1 + count_above(L[1:], limit)
    return count_above(L[1:], limit)


print(product([2, 3, 4]), product([]))
print(count_above([3.3, 5.0, 12.0, 1.8], 3.0))
