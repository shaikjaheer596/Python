def factorial(n):
    if n == 0:
        result = 1
    else:
        result = n * factorial(n - 1)
    return result
num=int(input("enter the value of factorial : "))
if num<0:
    print("dont give a negetive so don't give -num:")
else:
    print("the factorial of ",num,"is",factorial(num) )
