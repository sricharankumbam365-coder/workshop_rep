des=input("Enter the unit which you wanted to convert(c/f):")
if des=="c":
    c=int(input("Enter the celsius value: "))
    print(c,"celsius=",(9/5)*c+32,"farenheit")
elif des=='f':
    f=int(input("Enter the farenheit value: "))
    print(f,"farenheit=",(5/9)*f-32,"celsius")
else:
    print("Enter correct unit to convert")
    