from abc import ABC, abstractmethod
from turtle import shape



class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

    def __str__(self):
        return f"Rectangle({self.width}, {self.height})"

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * (self.radius ** 2)

    def perimeter(self):
        return 2 * 3.14 * self.radius

    def __str__(self):
        return f"Circle({self.radius})"
    
def print_area(shape: Shape):
    print(f"Area: {shape.area()}")

circle = Circle(5)
rectangle = Rectangle(4, 6)
print_area(circle)       # Output: Area: 78.5
print_area(rectangle)    # Output: Area: 24
print(f"radius: {circle.perimeter()}")  # Output: Perimeter: 31.400000000000002
print(f"Perimeter: {rectangle.perimeter()}")  # Output: Perimeter: 20
