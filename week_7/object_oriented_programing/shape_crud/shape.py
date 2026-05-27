
from abc import ABC, abstractmethod


class Shape(ABC):

    def __setattr__(self, name, value):
        if not isinstance(value, (int, float)):
            raise TypeError
        if value <= 0:
            raise ValueError
        super().__setattr__(name, value)
        


    @abstractmethod
    def get_area():
        pass

    @abstractmethod
    def get_perimeter():
        pass

    def __reper__(self):
        return  f"""
            Shape: {type(self).__name__}, size: {self.get_area()}, perimeter: {self.get_perimeter()} \n
            Param: {self.__dict__}
            """
            

    def __str__(self):
        return f"""
        Shape: {type(self).__name__}, size: {self.get_area()}, perimeter: {self.get_perimeter()}
        """
    
    def __eq__(self, other):
        return self.get_area() == other.get_area()
    
    def __lt__(self, other):
        return self.get_area() < other.get_area()
    
    def __gt__(self, other):
        return self.get_area() > other.get_area()
    
    def __add__(self, other):
        return self.get_area() + other.get_area()


