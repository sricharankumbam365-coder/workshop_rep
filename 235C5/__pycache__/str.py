st=input("Enter a String:")
c=0
d=0
s=0

for i in st:
    if i.isalpha():
        c=c+1
    elif i.isdigit():
        d=d+1
    else:
        s=s+1
print("The no of alphabets in string is:",c)
print("The no of digits in string is:",d)
print("The no of special characters in string is:",s)
