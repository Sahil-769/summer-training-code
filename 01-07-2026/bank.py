print("1.Choose Language\n2.Balance Enquiry\n3.Password Changed\n4.Help")
def check_account_Number(account, info):
    return str(account) in info

info ={
    "006314":{
        "name":"Rohit Sharma",
        "balance":10000,
        "password":"rohit123",
        "bank":"HDFC Bank",
        "transactions":{
            1:{
            "date":"01-07-2026",
            "time":"10:00 AM",
            "amount":5000,
            "type":"debit",
            },
            2:{
            "date":"01-07-2026",
            "time":"10:30 AM",
            "amount":2000,
            "type":"credit",
            },
            3:{
            "date":"01-07-2026",
            "time":"11:00 AM",
            "ammount":1000,
            "type":"debit",
            },
            4:{
            "date":"01-07-2026",
            "time":"11:30 AM",
            "amount":1500,
            "type":"credit",
            }
        }
    },
    "006315":{
        "name":"Virat Kohli",
        "balance":20000,
        "password":"virat123",
        "bank":"SBI Bank",
        "transactions":{
            1:{
            "date":"01-07-2026",
            "time":"10:00 AM",
            "amount":10000,
            "type":"debit",
            },
            2:{
            "date":"01-07-2026",
            "time":"10:30 AM",
            "amount":5000,
            "type":"credit",
            },
            3:{
            "date":"01-07-2026",
            "time":"11:00 AM",
            "ammount":2000,
            "type":"debit",
            },
            4:{
            "date":"01-07-2026",
            "time":"11:30 AM",
            "amount":3000,
            "type":"credit",
            }
        }
    },
    "006316":{
        "name":"MS Dhoni",
        "balance":15000,
        "password":"ms123",
        "bank":"ICICI Bank",
        "transactions":{
            1:{
            "date":"01-07-2026",
            "time":"10:00 AM",
            "amount":5000,
            "type":"debit",
            },
            2:{
            "date":"01-07-2026",
            "time":"10:30 AM",
            "amount":3000,
            "type":"credit",
            },
            3:{
            "date":"01-07-2026",
            "time":"11:00 AM",
            "ammount":1500,
            "type":"debit",
            },
            4:{
            "date":"01-07-2026",
            "time":"11:30 AM",
            "amount":2500,
            "type":"credit",
            }
        }
    },
    "006317":{
        "name":"Rishabh Pant",
        "balance":12000,
        "password":"rishabh123",
        "bank":"Axis Bank",
        "transactions":{
            1:{
            "date":"01-07-2026",
            "time":"10:00 AM",
            "amount":4000,
            "type":"debit",
            },
            2:{
            "date":"01-07-2026",
            "time":"10:30 AM",
            "amount":2000,
            "type":"credit",
            },
            3:{
            "date":"01-07-2026",
            "time":"11:00 AM",
            "ammount":1000,
            "type":"debit",
            },
            4:{
            "date":"01-07-2026",
            "time":"11:30 AM",
            "amount":1500,
            "type":"credit",
            }
        }
    }
}
acc_no = input("Enter your account number : ")
isAccount = False
if(check_account_Number(acc_no, info)):
    isAccount=True
else:
    print("Your Account Number is invalid")
if(isAccount):
    print("Hello", info[str(acc_no)]["name"])
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("1.English\n2.Hindi")
        lang = int(input("Enter your choice: "))
        if lang == 1:
            print("You have selected English")
        elif lang == 2:
            print("You have selected Hindi")
        else:
            print("Invalid choice")
    elif choice ==2 :
            print("Your account Balance is", info[str(acc_no)]["balance"])
    elif choice == 3:
            print("Your Password is", info[str(acc_no)]["password"])
            newPassword=input("Enter your Password : ")
            info[str(acc_no)]["password"]=newPassword
            print("Now Your Password is changed")
    elif choice==4:
        print("How Can i Help You ")
        
            
acc_no = input("Enter your account number: ")

if check_account_Number(acc_no, info):

    print("Hello", info[acc_no]["name"])

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("1. English")
        print("2. Hindi")
        lang = int(input("Enter your choice: "))

        if lang == 1:
            print("You have selected English")
        elif lang == 2:
            print("You have selected Hindi")
        else:
            print("Invalid choice")

    elif choice == 2:
        print("Your account balance is:", info[acc_no]["balance"])

    elif choice == 3:
        newPassword = input("Enter new password: ")
        info[acc_no]["password"] = newPassword
        print("Password changed successfully.")

    elif choice == 4:
        print("How can I help you?")

    else:
        print("Invalid choice")

else:
    print("Your account number is invalid.")