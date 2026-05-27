
from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def get_area():
        pass

    @abstractmethod
    def get_perimeter():
        pass

    @abstractmethod
    def __str__():
        pass
