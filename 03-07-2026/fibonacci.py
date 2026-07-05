def fibo(a):
    if(a==0):
        return 0
    if(a==1):
        return 1
    return fibo(a-1)+fibo(a-2)
a=int(input("Enter the Number: "))
print("Fibonacci of number ",a," is ",fibo(a))