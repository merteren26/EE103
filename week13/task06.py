def count_evens(L):
    if L == []:
        return 0
    if L[0] % 2 == 0:
        return 1 + count_evens(L[1:])
    return count_evens(L[1:])


print(count_evens([1, 2, 4, 7, 8]))
