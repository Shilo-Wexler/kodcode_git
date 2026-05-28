
# #q1

# class Student:
#     def __init__(self, name):

#         self._name = name
    
#     @property
#     def name(self):
#         return self._name
# a = Student('dana')
# print(a.name)
        

# #q2

# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     @property
#     def erea(self):
#         return self.width * self.height


# #q3

# class Thermometer:
#     def __init__(self, temp):
#         self.celsius = temp
    
#     @property
#     def celsius(self):
#         return self._celsius
    
#     @celsius.setter
#     def celsius(self, temp):
#         if temp < -273.15:
#             raise ValueError
#         self._celsius = temp

# #q4

# class BankAccount:
#     def __init__(self):
#         self._balance = 0

#     def withdraw(self, amount) -> None:
#         if (self.balance - amount < 0):
#             return
#         self._balance -= amount
    
#     def deposit(self, amount):
#         self._balance += amount


# #q5

# class Person:
#     def __init__(self, first_name, last_name):
#         self.first_name = first_name
#         self.last_name = last_name
#     @property
#     def full_name(self):
#         return f"{self.first_name} {self.last_name}"

# a = Person('shi', 'choen')
# print(a.full_name)

# #q6

# class Temperature:
#     def __init__(self, celsius):
#         self.celsius = celsius
    
#     @property
#     def celsius_to_fahrenheit(self):
#         return self.celsius * 1.8 + 32
    

# #q7

# class Calcularor:
#     def __init__(self):
#         pass

#     @staticmethod
#     def is_even(n):
#         return n % 2 == 0

# #8

# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
    
#     @classmethod
#     def from_tuple(cls, t):
#         return cls(t[0], t[1])


# #q9

# class User:
#     count = 0
#     def __init__(self):
#         User.count += 1

#     @classmethod
#     def how_many(cls):
#         return cls.count

#q10

class Product:
    def __init__(self, price, name):
        self._name = name
        self.price = price
    
    @property
    def name(self):
        return self._name
    
    @property
    def price (self):
        return self._price
    
    @price.setter
    def price(self, val):
        if val < 0:
            raise ValueError
        self._price = val

