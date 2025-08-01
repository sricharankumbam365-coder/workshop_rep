balance = 500
try:
    amt = float(input("Enter amount: "))
    if amt < 0:
        raise ValueError("Negative not allowed")
    balance += amt
except ValueError as e:
    print(e)
