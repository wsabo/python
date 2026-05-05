class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"{self.title} by {self.author}, {self.year}"
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def __iter__(self):
        self._index = 0
        return self

    def __next__(self):
        if self._index >= len(self.books):
            raise StopIteration
        book = self.books[self._index]
        self._index += 1
        return book

lib = Library()
lib.add_book(Book("Война и мир", "Толстой", 1869))
lib.add_book(Book("Преступление и наказание", "Достоевский", 1866))
lib.add_book(Book("Мастер и Маргарита", "Булгаков", 1967))

for book in lib:
    print(book)