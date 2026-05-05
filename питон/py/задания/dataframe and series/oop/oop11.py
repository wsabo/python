class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"Название: {self.title}, Автор: {self.author}, Год выпуска: {self.year}"

b = Book("Мастер и Маргарита", "Булгаков", 1967)
print(b)  # Название: Мастер и Маргарита, Автор: Булгаков, Год выпуска: 1967