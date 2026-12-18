#OOP.1
# class Book:
#     def __init__(self, title, author, pages):
#         self.title = title
#         self.author = author
#         self.pages = pages 

#     def info(self):
#         return f"{self.title} — {self.author} ({self.pages})"

#     def is_long(self):
#         return self.pages > 300

# book1 = Book("Python", "Ann", 300)
# book2 = Book("Python", "Bob", 302)
# print(book1.is_long(), book1.info())
# print(book2.is_long(), book2.info())

#OOP.2
# class Counter:
#     def __init__(self, start=0):
#         self.value = start

#     def increase(self, step=1):
#         self.value += step
#         return self.value

#     def reset(self):
#         self.value = 0
#         return self.value

# c1 = Counter()
# c2 = Counter(10)

# print(c2.increase(3))
# print(c2.reset())
# print(c1.increase())

#OOP.3
# class Book:
#     def __init__(self, title, author, pages):
#         self.title = title
#         self.author = author
#         self.pages = pages 

#     def info(self):
#         return f"{self.title} — {self.author} ({self.pages})"
    
#     def is_long(self):
#         return self.pages > 300

# def long_titles(books):
#     return [book.title for book in books if book.is_long()]

# books = [Book("A", "Ann", 300), Book("B", "Bob", 302)]
# print(long_titles(books))
# print(long_titles([]))

#OOP.4
# class Pet:
#     def __init__(self, name, energy=50):
#         self.name = name
#         self._set_energy(energy)

#     @property
#     def energy(self):
#         return self._energy
    
#     def _set_energy(self, value):
#         self._energy = max(0, min(100, value))

#     def rest(self):
#         self._set_energy(self._energy + 20)
#         return self._energy

#     def play(self):
#         self._set_energy(self._energy - 15)
#         return self._energy

# p1 = Pet("a", 85)
# p2 = Pet('b', 5)
# print(p1.rest())
# print(p2.play())

#OOP.5
# class Wallet:
#     def __init__(self, balance=0):
#         self._set_ball(balance)

#     @property
#     def balance(self):
#         return self._balance

#     def _set_ball(self, balance):
#         self._balance = int(balance)
#         if self._balance < 0: self._balance = 0

#     def deposit(self, amount):
#         if amount > 0:
#             self._set_ball(self._balance + amount)
#             return True
#         else: 
#             return False

#     def withdraw(self, amount):
#         if amount > 0 and self._balance >= amount:
#             self._set_ball(self._balance - amount)
#             return True
#         else: 
#             return False

# w1 = Wallet(100)
# print(w1.withdraw(120))
# print(w1.balance)
# print(w1.withdraw(30))
# print(w1.balance)

#OOP.6
# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def info(self):
#         return f"{self.name}, age {self.age}"

#     def make_sound(self):
#         return "..."


# class Dog(Animal):
#     def make_sound(self):
#         return "Woof"

# class Cat(Animal):
#     def make_sound(self):
#         return "Meow"

# class Bird(Animal):
#     def __init__(self, name, age, can_fly):
#         super().__init__(name, age)
#         self.can_fly = can_fly

#     def make_sound(self):
#         return "Chirp"

#     def fly(self):
#         if self.can_fly:
#             return "Flying"
#         else:
#             return "Cannot fly"

# print(Bird('Kiwi', 2, False).fly())
# print(Bird('Rio', 1, True).fly())
# print(Dog('Rio', 1).make_sound())

#OOP.7
# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def info(self):
#         return f"{self.name}, age {self.age}"

#     def make_sound(self):
#         return "..."


# class Dog(Animal):
#     def make_sound(self):
#         return "Woof"

# class Cat(Animal):
#     def make_sound(self):
#         return "Meow"

# class Bird(Animal):
#     def __init__(self, name, age, can_fly):
#         super().__init__(name, age)
#         self.can_fly = can_fly

#     def make_sound(self):
#         return "Chirp"

#     def fly(self):
#         if self.can_fly:
#             return "Flying"
#         else:
#             return "Cannot fly"

# def sound_report(animals):
#     sounds = []
#     for animal in animals:
#         sounds.append(f"{animal.name}: {animal.make_sound()}")
#     return sounds


# animals = [Dog("Rex", 3), Cat("Mia", 2), Bird("Rio", 1, True)]
# print(sound_report(animals))  

#OOP.8

# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def info(self):
#         return f"{self.name}, age {self.age}"

#     def make_sound(self):
#         return "..."

# class Dog(Animal):
#     def make_sound(self):
#         return "Woof"

# class Cat(Animal):
#     def make_sound(self):
#         return "Meow"

# class Bird(Animal):
#     def __init__(self, name, age, can_fly):
#         super().__init__(name, age)
#         self.can_fly = can_fly

#     def make_sound(self):
#         return "Chirp"

#     def fly(self):
#         if self.can_fly:
#             return "Flying"
#         else:
#             return "Cannot fly"
    
# class Shelter:
#     def __init__(self):
#         self._animals = []

#     def add(self, animal):
#         self._animals.append(animal)

#     def names(self):
#         return [animal.name for animal in self._animals]

#     def sounds(self):
#         return [f"{animal.name}: {animal.make_sound()}" for animal in self._animals]

#     def remove(self, name):
#         for i, animal in enumerate(self._animals):
#             if animal.name == name:
#                 self._animals.pop(i)
#                 return True
#         return False


# sh1 = Shelter()
# sh1.add(Dog("Rex", 2))
# sh1.add(Cat("Mia", 1))

# print(sh1.sounds())        
# print(sh1.remove("Rex"))   
# print(sh1.names())         
# print(sh1.remove("Bob"))   

#OOP.9
# from math import pi
# from abc import ABC, abstractmethod 

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Rectangle(Shape):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height
         

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return pi * (self.radius)**2

# def total_area(shapes):
#     return sum(shape.area() for shape in shapes)

# examples_of_shapes = (Circle(2), Rectangle(4, 5))
# print(total_area(examples_of_shapes))
# print(total_area([]))

#OOP.10
class Ticket:
    total = 0

    def __init__(self, name):
        self.name = name
        Ticket.total += 1

    @classmethod
    def from_text(cls, text):
        new_text = text.strip()
        return cls(new_text)

    @staticmethod
    def valid_name(text):
        return bool(text.strip())

t1 = ''
t2 = "  Ann "
print(Ticket.valid_name(t1))
print(Ticket.valid_name(t2))
print(Ticket.from_text(t2).name)
print(Ticket.from_text(t1).name)
print(Ticket.total)