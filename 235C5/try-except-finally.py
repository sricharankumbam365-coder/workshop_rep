try:
    x = 1 / 0
except ZeroDivisionError:
    print("Divided by zero")
finally:
    print("Cleanup done")
