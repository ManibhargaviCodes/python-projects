print("------MINI CALCULATOR ------")
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))

print("1. Addition")
print("2. Substraction")
print("3. Multiplication")
print("4. Division")

choice=int(input("Enter choice:"))

if choice==1:
    print("Answer =",a+b)
elif choice==2:
    print("Answer =",a-b)
elif choice==3:
    print("Answer =",a*b)
elif choice==4:
    print("Answer =",a/b)
else:
    print("Invalid choice")
