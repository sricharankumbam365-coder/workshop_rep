from ops import add,subtract,multiply,divide 
a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
op=input("Enter the operation to be performed (+,-,*,/):")
if op == '+':
    print(add(a,b))
elif op =='-':
    (printsubtract(a,b))
elif op =='*':
    print(multiply(a,b))
elif op =='/':
    print(divide(a,b))
else:
    print("Invalid operator")
