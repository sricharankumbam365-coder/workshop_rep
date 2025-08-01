try:
    a = int(input())
    b = int(input())
    op = input()
    if op == '/': print(a / b)
    elif op == '*': print(a * b)
    elif op == '+': print(a + b)
    elif op == '-': print(a - b)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Invalid input")
