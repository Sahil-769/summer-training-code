a=int(input("Enter the First Number : "))
b=int(input("Enter the Second Number : "))
print("1.+ for addition\n2.- for subtraction\n3.* for multiplication\n4./ for division\n5.% for modulus")
Move=True
while Move:
    oprator=input("Enter the Operation number which you want to do : ")
    if oprator == "1":
        print("Result : ", a + b)
    elif oprator == "2":
        print("Result : ", a - b)
    elif oprator == "3":
        print("Result : ", a * b)
    elif oprator == "4":
        print("Result : ", a / b)
    elif oprator == "5":
        print("Result : ", a % b)
    else:
        print("Invalid Operation")
    while(True):
        print("Do you want to continue? (y/n)")
        choice=input()
        if choice.lower() not in ('y', 'n'):
            print("Invalid choice. Please enter 'y' or 'n'.")
        if choice.lower() == 'n':
            Move=False
            break
        if choice.lower() == 'y':
            break
    if(Move==False):
        break
    