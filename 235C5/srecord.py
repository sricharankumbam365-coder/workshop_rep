students = []
for _ in range(3):
    name = input("Name: ")
    marks = list(map(int, input("Enter 3 marks: ").split()))
    students.append({'name': name, 'marks': marks})
for s in students:
    print(s['name'], ":", sum(s['marks'])/3)
