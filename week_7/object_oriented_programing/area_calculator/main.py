
from circle import Circle
from hexagon import Hexagon
from rectangle import Rectangle
from square import Square
from triangle import Triangle


shapes = (
    Circle(3), Hexagon(5), Rectangle(3, 9), 
    Square(8), Triangle(5, 7, 5, 4, 6)
    )


for shape in shapes:
    print(shape)


shape1 = Circle(6)
shape2 = Square(8)
print(shape1 == shape2)
print(shape1 > shape2)
print(shape1 < shape2)
print(shape1 + shape2)