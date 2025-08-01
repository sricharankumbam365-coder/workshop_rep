grades = (("Math", 80), ("Science", 90), ("English", 85))
gpa = sum(score for _, score in grades) / len(grades)
print("GPA:", gpa)
