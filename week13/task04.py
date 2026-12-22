def index_of(L, e):
    if L == []:
        return -1
    if L[0] == e:
        return 0
    index = index_of(L[1:], e)
    if index == -1:
        return -1
    return index + 1


print(index_of([4, 7, 9, 7], 7))
print(index_of([4, 7], 5), index_of([], 1))
