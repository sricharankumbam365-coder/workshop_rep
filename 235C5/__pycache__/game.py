import random
n = random.randint(1, 100)
while True:
    guess = int(input("Guess the number: "))
    if guess == n:
        print("Correct!")
        break
    elif guess < n:
        print("Too low")
    else:
        print("Too high")
