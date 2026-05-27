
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

