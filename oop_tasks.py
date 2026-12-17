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
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages 

    def info(self):
        return f"{self.title} — {self.author} ({self.pages})"
    
    def is_long(self):
        return self.pages > 300

def long_titles(books):
    return [book.title for book in books if book.is_long()]

books = [Book("A", "Ann", 300), Book("B", "Bob", 302)]
print(long_titles(books))
print(long_titles([]))