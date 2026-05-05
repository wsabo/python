class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @staticmethod
    def is_adult(age):
        return age >= 18
person1 = Person("Alice", 30)
person2 = Person("Bob", 15)
print(Person.is_adult(person1.age))  # Output: True
print(Person.is_adult(person2.age))  # Output: False