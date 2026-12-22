class LED:
    def __init__(self, color):
        self.color = color
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def status(self):
        if self.is_on:
            return self.color + " LED is on"
        return self.color + " LED is off"


red = LED("red")
green = LED("green")
print(red.color, red.is_on)
red.turn_on()
print(red.status())
print(green.status())
