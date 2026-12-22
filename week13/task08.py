def total_of_lists(L):
    if L == []:
        return 0
    return sum(L[0]) + total_of_lists(L[1:])


def count_all(L):
    if L == []:
        return 0
    return len(L[0]) + count_all(L[1:])


data = [[1, 2], [3], [4, 5, 6]]
print(total_of_lists(data), count_all(data))
