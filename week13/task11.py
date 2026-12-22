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


r1 = Resistor(100)
r2 = Resistor(300)
print(r1.current(5), r1.power(5))
print(r1.series(r2).R, r1.parallel(r2).R)
