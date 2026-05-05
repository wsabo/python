from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car starting")

    def stop(self):
        print("Car stopping")

class Bicycle(Vehicle):
    def start(self):
        print("Bicycle starting")

    def stop(self):
        print("Bicycle stopping")
car = Car()
bicycle = Bicycle()
car.start()
car.stop()
bicycle.start()
bicycle.stop()