from calculator import Shape


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def get_area(self):
        return round((self.width * self.height), 2)
    
    def get_perimeter(self):
        return round((self.width * 2 +  self.height * 2), 2)
    
    def __str__(self):
        return f"Shape: {type(self).__name__}, size: {self.get_area()}, perimeter: {self.get_perimeter()}"
    

        
