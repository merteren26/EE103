class Battery:
    def __init__(self, capacity):
        self.capacity = capacity
        self.charge = capacity

    def use(self, mA, hours):
        self.charge = max(0, self.charge - mA * hours)
        return self.charge

    def percent(self):
        return 100 * self.charge / self.capacity

    def recharge(self):
        self.charge = self.capacity


b = Battery(2000)
print(b.use(500, 2), b.percent())
print(b.use(800, 2), b.percent())
b.recharge()
print(b.charge)
