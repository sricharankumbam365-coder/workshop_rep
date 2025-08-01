n = int(input("Enter number of items: "))
items = []
for _ in range(n):
    name = input("Product name: ")
    price = float(input("Price: "))
    items.append((name, price))
total = sum(price for _, price in items)
print("\nBILL")
for name, price in items:
    print(f"{name}: ₹{price:.2f}")
print("Total:", total)
