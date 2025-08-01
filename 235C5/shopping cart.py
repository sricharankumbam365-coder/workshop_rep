cart = []
for _ in range(3):
    name = input("Item: ")
    qty = int(input("Quantity: "))
    price = float(input("Price: "))
    cart.append({'item': name, 'qty': qty, 'price': price})
total = sum(i['qty'] * i['price'] for i in cart)
print("Total:", total)
