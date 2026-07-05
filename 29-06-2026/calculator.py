a=int(input("Enter the First Value : "))
b=int(input("Enter the Second Value : "))
print("Enter the serial number to perform which operation ")
print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. modulus\n6. floor\n")
Operation=int(input("Enter the serial number to perform the operation : "))
if(Operation==1):
    print(a+b)
elif(Operation==2):
    print(a-b)
elif(Operation==3):
    print(a*b)
elif(Operation==4):
    if(b==0):
        print("Division by zero is not possible")
    else:
        print(a/b)
elif(Operation==5):
    print(a%b)
elif(Operation==6):
    print(a//b)
    
else:
    print("Serial Number not found ")
