import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


r = float(input("Enter radius: "))

c = Circle(r)

print("Area =", round(c.area(), 2))
print("Perimeter =", round(c.perimeter(), 2))