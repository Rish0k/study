#Task H1
class Product:
    def __init__(self, name, price):
        self.name = name
        self._price = max(0, price)

    @property
    def price(self):
        return self._price

    def discount(self, percent):
        if 0 <= percent <= 100:
            self._price = self._price * (1 - percent / 100)
            return True
        return False

p1 = Product("Phone", 1000)
print(p1.price)
print(p1.discount(20), p1.price)
print(p1.discount(150), p1.price)

p2 = Product("Pen", -50)
print(p2.price)


#H2
class Timer:
    def __init__(self, seconds=0):
        self.seconds = max(0, seconds)

    def tick(self, step=1):
        self.seconds = max(0, self.seconds - step)

    def is_done(self):
        return self.seconds == 0

t1 = Timer(5)
t2 = Timer(-3)
t1.tick(2)
print(t1.seconds, t1.is_done())
t1.tick(10)
print(t1.seconds, t1.is_done())
print(t2.seconds, t2.is_done())


#H3
class Course:
    def __init__(self, title):
        self.title = title
        self.students = []

    def enroll(self, name):
        a = name.strip()
        if not a or a in self.students:
            return False
        self.students.append(a)
        return True

    def count(self):
        return len(self.students)

c1 = Course("Python")
c2 = Course("Math")
print(c1.enroll("Katya"))
print(c1.enroll("Katya"))
print(c1.enroll("   "))
print(c1.count(), c2.count())


#H4
class Email:
    def send(self, message):
        return f"Email: {message}"

class SMS:
    def send(self, message):
        return f"SMS: {message}"

def notify_all(channels, message):
    res = []
    for ch in channels:
        res.append(ch.send(message))
    return res

channels = [Email(), SMS()]
print(notify_all(channels, "Hello"))


#H5
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        return f"{self.title} — {self.author} ({self.pages})"

    def is_long(self):
        return self.pages > 300

class Library:
    def __init__(self):
        self._books = []

    def add(self, book):
        self._books.append(book)

    def find(self, title):
        for b in self._books:
            if b.title == title:
                return b
        return None

    def long_titles(self):
        res = []
        for b in self._books:
            if b.is_long():
                res.append(b.title)
        return res

lib = Library()
lib.add(Book("Python", "Ann", 300))
lib.add(Book("Algorithms", "Bob", 450))
lib.add(Book("OOP", "Max", 350))

book = lib.find("Algorithms")
print(book.info())
print(lib.find("Unknown"))
print(lib.long_titles())


#H6
from abc import ABC, abstractmethod

class Exporter(ABC):
    @abstractmethod
    def export(self, rows):
        pass

class TextExporter(Exporter):
    def export(self, rows):
        return "\n".join(rows)

class CsvExporter(Exporter):
    def export(self, rows):
        return ",".join(rows)

exporters = [TextExporter(), CsvExporter()]
data = ["name", "age", "grade"]

for exp in exporters:
    print(exp.export(data))
    print(repr(exp.export([])))