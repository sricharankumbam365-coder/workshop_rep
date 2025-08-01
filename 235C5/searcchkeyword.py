word = input("Enter word to search: ")
with open("sample.txt", "r") as f:
    for i, line in enumerate(f, 1):
        if word in line:
            print("Found in line", i)
