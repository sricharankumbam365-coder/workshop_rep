import random, string
chars = string.ascii_letters + string.digits + string.punctuation
print("".join(random.choice(chars) for _ in range(12)))
