class person():
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        return f"Name: {self.name}, Age: {self.age}"

person1 = person("Naveen", 27)
person2 = person("Muthu", 55)
print(person1.display_info())
print(person2.display_info())


#multiple inheritance
class A:
    def showA(self):
        print("A")

class B:
    def showB(self):
        print("B")

class C(A, B):
    pass


obj = C()
obj.showB()


#abstract class
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car started")
class EvCar(Vehicle):
    def start(self):
        print("Car powered by electricity started")


car1 = Car()
car1.start()
ev_car = EvCar()
ev_car.start()