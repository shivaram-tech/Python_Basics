# Write a program to find given number factorial

def factorial(a):
    fact=1
    for i in range(1,1+a):
        fact*=i
    print(fact)

num=int(input("Enter a number: "))
factorial(num)