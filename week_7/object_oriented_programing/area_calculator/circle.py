
import math

from calculator import Shape


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        self.name = f"{type(self).__name__}"
    
    def get_area(self):
        return math.pi * self.radius ** 2
    
    def get_perimeter(self):
        return (self.radius * math.pi) * 2

    def __str__(self):
        return f"Shape: {self.name}, size: {self.get_area()}, perimeter: {self.get_perimeter()}"


print(Circle(6))