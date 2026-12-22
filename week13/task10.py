class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

    def larger(self, other):
        if self.area() >= other.area():
            return self
        return other


r = Rectangle(3, 4)
s = Rectangle(5, 5)
print(r.area(), r.perimeter())
print(r.is_square(), s.is_square())
print(r.larger(s).area())
