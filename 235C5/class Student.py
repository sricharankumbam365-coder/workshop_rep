class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def grade(self):
        avg = sum(self.marks)/len(self.marks)
        return "Pass" if avg >= 50 else "Fail"

s = Student("Alex", [60, 70, 80])
print(s.name, s.grade())
