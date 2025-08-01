with open("students.txt", "w") as f:
    for _ in range(2):
        name = input("Name: ")
        marks = input("Marks: ")
        f.write(f"{name},{marks}\n")
with open("students.txt", "r") as f:
    print(f.read())
