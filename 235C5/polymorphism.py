class Vehicle:
    def drive(self): print("Driving")
class Car(Vehicle):
    def drive(self): print("Driving car")
class Bike(Vehicle):
    def drive(self): print("Riding bike")

v = Vehicle()
c = Car()
b = Bike()
v.drive()
c.drive()
b.drive()
