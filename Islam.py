#OOP.1
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages 

    def info(self):
        return f"{self.title} — {self.author} ({self.pages})"

    def is_long(self):
        return self.pages > 300

book1 = Book("Python", "Ann", 300)
book2 = Book("Python", "Bob", 302)
print(book1.is_long(), book1.info())
print(book2.is_long(), book2.info())