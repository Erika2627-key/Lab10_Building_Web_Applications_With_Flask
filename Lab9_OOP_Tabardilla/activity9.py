
import random
import os
from abc import ABC, abstractmethod

# 1. Creating a Class and Object
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        return f"{self.year} {self.brand} {self.model}"

my_car = Car("Toyota", "Corolla", 2022)
print(my_car.display_info())


# TRY IT 1: Laptop
class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"{self.brand}, {self.processor}, {self.ram}"

my_laptop = Laptop("Acer", "Intel Core i5", "8GB")
print(my_laptop.get_specs())


# 2. Encapsulation
class StudentRecord:
    def __init__(self):
        self.__grades = []

    def add_grade(self, grade):
        self.__grades.append(grade)

    def get_grades(self):
        return self.__grades

student = StudentRecord()
student.add_grade(90)
student.add_grade(95)
student.add_grade(88)
print(student.get_grades())


# 3. Inheritance
class Device:
    def __init__(self, device_name):
        self.device_name = device_name

    def power_on(self):
        return "Device is turning on"

class Smartphone(Device):
    def power_on(self):
        return f"{self.device_name} is booting up"

device = Device("Generic Device")
phone = Smartphone("Samsung")
print(device.power_on())
print(phone.power_on())


# 4. Polymorphism
class Device:
    def power_on(self):
        return "Device is turning on"

class Smartphone(Device):
    def power_on(self):
        return "Smartphone is starting"

class Laptop(Device):
    def power_on(self):
        return "Laptop is starting"

def start_device(device):
    print(device.power_on())

start_device(Smartphone())
start_device(Laptop())


# 5. Object-Oriented Libraries
print("Random number:", random.random())
print("Operating system:", os.name)


# 6. Static Method
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9/5) + 32

temp = float(input("Enter temperature in Celsius: "))
print("Fahrenheit:", TemperatureConverter.celsius_to_fahrenheit(temp))


# 7. Operator Overloading
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def display(self):
        return f"({self.x}, {self.y})"

v1 = Vector(5, 3)
v2 = Vector(2, 1)
print("Addition:", (v1 + v2).display())
print("Subtraction:", (v1 - v2).display())


# 8. Abstract Classes
class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass

class Refrigerator(Appliance):
    def turn_on(self):
        return "Refrigerator is now cooling."

fridge = Refrigerator()
print(fridge.turn_on())


# 9. Method Resolution Order (MRO)
class A:
    def show(self):
        print("Class A")

class B(A):
    def show(self):
        print("Class B")

class C(A):
    def show(self):
        print("Class C")

class D(B, C):
    pass

obj = D()
obj.show()
print(D.mro())
