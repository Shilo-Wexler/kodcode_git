import math

from calculator import Shape

class Hexagon(Shape):
    def __init__(self, side):
        self.side = side
        self.name = f"{type(self).__name__}"

    def get_area(self):
        return (3 * math.sqrt(3) * self.side ** 2) /2
    
    def get_perimeter(self):
        return self.side * 6
    
    def __str__(self):
        return f"Shape: {self.name}, size: {self.get_area()}, perimeter: {self.get_perimeter()}"
        