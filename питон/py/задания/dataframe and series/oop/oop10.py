class Rectangle:
    def __init__(self):
        self.width = None
        self.height = None

    def set_dimensions(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Длина и ширина должны быть положительными числами.")
        self.width = width
        self.height = height

r = Rectangle()
try:
    r.set_dimensions(-3, 5)
except ValueError as e:
    print(f"Ошибка: {e}")  # Ошибка: Длина и ширина должны быть положительными числами.