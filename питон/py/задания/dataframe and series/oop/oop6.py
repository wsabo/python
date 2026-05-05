class Person:
    _count = 0

    def __init__(self, name, age):
        if not Person.is_valid_name(name):
            raise ValueError("Имя должно быть строкой.")
        self.name = name
        self.age = age
        Person._count += 1

    @staticmethod
    def is_valid_name(name):
        return isinstance(name, str)

    @classmethod
    def get_count(cls):
        return cls._count

p1 = Person("Анна", 25)
p2 = Person("Борис", 30)
print(Person.get_count())          # 2
print(Person.is_valid_name("Том")) # True