class Resistor:
    def __init__(self, R):
        self.R = R

    def current(self, V):
        return V / self.R

    def power(self, V):
        return V ** 2 / self.R

    def series(self, other):
        return Resistor(self.R + other.R)

    def parallel(self, other):
        return Resistor(self.R * other.R / (self.R + other.R))


def total_series(L):
    if L == []:
        return 0
    return L[0].R + total_series(L[1:])


def total_parallel(L):
    if not L:
        raise ValueError("At least one resistor is required")
    if len(L) == 1:
        return L[0]
    return L[0].parallel(total_parallel(L[1:]))


L = [Resistor(100), Resistor(220), Resistor(330)]
print(total_series(L))
P = [Resistor(100), Resistor(100), Resistor(50)]
print(total_parallel(P).R)
