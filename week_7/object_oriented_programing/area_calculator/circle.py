
import math

from calculator import Shape


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def get_area(self):
        return round((math.pi * self.radius ** 2), 2)
    
    def get_perimeter(self):
        return round(((self.radius * math.pi) * 2), 2)
