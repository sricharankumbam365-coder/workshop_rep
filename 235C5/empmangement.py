class Employee:
    count = 0
    def __init__(self, name):
        self.name = name
        Employee.count += 1
    @staticmethod
    def total():
        return Employee.count

e1 = Employee("A")
e2 = Employee("B")
print("Total:", Employee.total())
