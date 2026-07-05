a=int(input("Enter the consumed units of Electricity:  "))
ammount=0
if(a<=200):
    print("The Electricity bill is : ",ammount)
elif(a>200 and a<=400):
    ammount=(a-200)*4.5
    print("The electricity bill is : ",ammount)
elif(a>400 and a<=1200 ):
    ammount=(a-200)*6.5
    print("The electricity bill is : ",ammount)
else:
    print("You consummed huge ammount of units ")