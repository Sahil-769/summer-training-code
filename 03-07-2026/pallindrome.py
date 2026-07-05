a=input("Enter the String : ")
isPalindrome=True
print("I will check whether the given string is palindrome or not")
for i in range(0,int(len(a)/2)):
    if(a[i]!=a[len(a)-1-i]):
        isPalindrome=False
        break
    else:
        isPalindrome=True
if(isPalindrome):
    print("This is a palindrome")
else:
    print("This is not a palindrome")