
# #q1

# class Animal:
#     def speak():
#         return '...'
    
# class Dog(Animal):
#     def speak():
#         return 'woof'
    
# #q2

# class Vehicle:
#     def describe():
#         return 'a vehicle'
    
# class Car(Vehicle):
#     pass


# print (Car.describe())

# #q3

# class Person:
#     def __init__(self, name):
#         self.name = name

# class Student(Person):
#     def __init__(self, name, school):
#         super().__init__(name)
#         self.school = school

# a = Student('shalom', 'Open University')
# print (a.name, a.school)

        
# #q4
# from datetime import datetime

# class Logger:
#     def log(self, msg):
#         return msg

# class TimeLogger(Logger):
#     def log(self, msg):
#         return f"[{datetime.now()}] {super().log(msg)}"

# print(TimeLogger().log('hi'))

# #q5

# import math

# class Square:
#     def __init__(self, side):
#         self.side = side

#     def area(self):
#         return self.side * self.side


# class Circle:
#     def __init__(self, r):
#         self.r = r
    
#     def area(self):
#         return self.r * self.r * math.pi
    
# class Triangle:
#     def __init__(self, base, height):
#         self.base = base
#         self.height = height

#     def area(self):
#         return (self.base * self.height) / 2


# def total_area(shapes):
#     return sum(s.area() for s in shapes)

# #q6

# class Cat:
#     def speak(self):
#         return 'miaw'

# class Duck:
#     def speak(self):
#         return "ga ga"

# def make_them_speak(animals):
#     for animal in animals:
#         print(animal.speak())

# make_them_speak([Cat(), Duck()])


# #q7

# class Animal:
#     def __init__(self, age):
#         self.age = age

# class Mannal(Animal):
#     def __init__(self, age, has_legs):
#         super().__init__(age)
#         self.has_legs = has_legs

# class Dog(Mannal):
#     def __init__(self, age, name):
#         super().__init__(age, has_legs = True)
#         self.name = name


# #q8

# def count_dogs(animals):
#     sum (isinstance(a, Dog) for a in animals)

# #q9
# import math


# class Shape:
#     pass

# class Square(Shape):
#     def __init__(self, side):
#         self.side = side
#         self.size = self.side * self.side
    
#     def __str__(self):
#         return f"side: {self.side}, size: {self.size}"
#     __repr__ = __str__
    

# class Circle(Shape):
#     def __init__(self, r):
#         self.r = r
#         self.size = self.r * self.r * math.pi
#     def __str__(self):
#         return f"radius: {self.r}, size: {self.size}"
#     __repr__ = __str__

# print([Square(4), Circle(2)])

# q10

from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class CashPayment(Payment):
    def pay(self, amount):
        return -amount


class CardPayment(Payment):
    def pay(self, amount):
        return -amount
