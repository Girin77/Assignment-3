def factorial(num):
    if num==1:
        return 1
    else:
        fact = num*factorial(num-1)
        return fact
num=int(input("Enter a number : "))
result=factorial(num)
print(f"Factorial of {num} is {result}")         