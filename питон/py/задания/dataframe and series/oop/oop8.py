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
        print("Автомобиль заводится: включается двигатель.")

    def stop(self):
        print("Автомобиль останавливается: двигатель выключен.")

class Bike(Vehicle):
    def start(self):
        print("Велосипед трогается: начинаем крутить педали.")

    def stop(self):
        print("Велосипед останавливается: тормозим.")

for v in [Car(), Bike()]:
    v.start()
    v.stop()