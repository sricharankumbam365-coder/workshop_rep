with open("diary.txt", "a") as f:
    f.write(input("Write entry: ") + "\n")
with open("diary.txt", "r") as f:
    print(f.read())
