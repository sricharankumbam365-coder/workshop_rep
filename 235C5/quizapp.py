questions = {"2+2": "4", "Capital of India": "Delhi"}
while True:
    for q, a in questions.items():
        ans = input(q + ": ")
        print("Correct" if ans.lower() == a.lower() else "Wrong")
    if input("Continue? (y/n): ") == 'n':
        break
