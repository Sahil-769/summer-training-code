#BankAccount System
# Q2. Bank Account
# Create a BankAccount class with Account Holder Name, Account Number, Balance.
# Methods: deposit(), withdraw(), display_balance().
# Conditions: Deposit must be positive and withdrawal cannot exceed balance.

class Bank:
    def __init__(self):
        self.name=""
        self.account_number=0
        self.balance=0
        self.pin=0
    def get_data(self):
        self.name=input("Enter the Name : ")
        self.account_number=int(input("Enter the account number : "))
        self.balance=0
        self.pin=int(input("Enter the Pin : "))
    def display_data(self):
        pin=int(input("Enter the Pin: "))
        if(pin==self.pin):
            print("-----Details-----")
            print("Account Number of the account holders : ",self.account_number)
            print("Name of the account holders : ",self.name)
            print("Balance is :",self.balance)
        else:
            print("Invalid Pin Code")
    def deposite(self):
        ammount=int(input("Enter the  deposite ammount: "))
        self.balance+=ammount
    def withdraw(self):
        ammount=int(input("Enter the withdraw Ammount"))
        if(self.balance < ammount):
            print("insufficient balance")
        else:
            self.balance=self.balance-ammount
                
    def displayBalance(self):
        print("Balance is :",self.balance)
p1=Bank()
p1.get_data()
while True:
    print("----Data Successfully Stored----")
    print("Enter the number to perform the Task :\n1.Display Data \n2. Deposite \n3. Withdraw\n4. Display Balance")
    ch = int(input("Enter the choice "))
    if(ch==1):
        p1.display_data()
    elif(ch==2):
        p1.deposite()
    elif(ch==3):
        p1.withdraw()
    elif(ch==4):
        p1.displayBalance()
    else:
        print("INVALID CHOICE")
        
    choose=input("Do you want to cotinue y/n : ").lower()
    if(choose!="y" ):
        break