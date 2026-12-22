def all_positive_buggy(L):
    if len(L) == 1:
        return L[0] > 0
    return all_positive_buggy(L[1:])


def all_positive(L):
    if L == []:
        return True
    return L[0] > 0 and all_positive(L[1:])


print("Original:", all_positive_buggy([3, -1, 5]))
print("Fixed:", all_positive([]), all_positive([3, -1, 5]))
