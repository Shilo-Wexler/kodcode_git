
# #q1

# class Dog:
#     def __init__(self, name):
#         self.name = name
    
#     def bark(self):
#         return (f"<{self.name}> says woof")

# print(Dog('Rex').bark())

# #q2

# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#     def area(self):
#         return self.width * self.height


# #q3

# class Counter:
#     def __init__(self):
#         self.count = 0
    
#     def increment(self):
#         self.count += 1
    
#     def get_value(self):
#         return self.count
    
# c = Counter()
# c.increment()
# c.increment()

# print(c.get_value())


# #q4

# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
    
#     def __str__(self):
#         return (f"({self.x}, {self.y})")
    

# #q5


# class BankAccount:
#     def __init__(self):
#         self._balance = 0
    
#     def deposit(self, amount: str) -> None:
#         if self.deposit <= 0:
#             return
#         self._balance += amount
    
#     def withdraw(self, amount) -> None:
#         if amount < 0:
#             amount = -amount
#         if self._balance - amount < 0:
#             return
#         self._balance -= amount
     

# #q6

# class Temperature:
#     def __init__(self, d_celsius):
#         self.celsius = d_celsius
    
#     def to_fahrenheit(self) -> float:
#         return self.celsius * 1.8 + 32


# #q7

# class Student:
#     school = 'kodcode'
#     def __init__(self, name):
#         self.name = name
    

# #q8

# class Player:
#     counter = 0
#     def __init__(self):
#         counter += 1

# #q9

# class Money:
#     def __init__(self, amount):
#         self.amount = amount
    
#     def is_more_then(self, other):
#         if type(other)== type(self):
#             return self.amount > other.amount


#q10

class Playlist:
    def __init__ (self):
        self.songs = []

    def add (self, title):
        self.songs.append(title)


    def remove_title (self, title):
        if title in self.songs:
            self.songs.remove(title)
    
    def count_title(self):
        return len(self.songs)
    
    def __str__(self):
        return f"{self.songs}"
    