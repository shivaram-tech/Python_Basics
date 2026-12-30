# Functions:
# Function is reusable block of code used to perform a 
# specific task

# syntax:

# def function_name(arguments1,argument2):
# def condition
# print()
# return Value

# Types of functions 
# 1.Default aruguments: Default argument use a predefined
# value when no value is passed during the function call.

# 2.keyword arguments: pass values using parameter names,
# so argument order does not matter.

# 3.Positional argumnets: values are assigned to parameters 
# based on their order in the function call.


# Practiced programs:

# Create a function to add two numbers.

# def sum(a,b):
#     return a+b
# print(sum(2,3))

# Create a function to check whether a number is even or odd.

# def even_odd(a):
#     if a % 2==0:
#         print(a,"Number is even")
#     else:
#         print(a,"Number is odd")   

# n=int(input("Enter a number:"))
# even_odd(n) 

# Create a function find sqaure and cube of a number

# def square_cube(a):
#     squre=a*a
#     print("Square of Given number of",a,"is",squre)
#     cube=a*a*a
#     print("Cube of given number of",a,"is",cube)
# n=int(input("Enter a number: "))
# square_cube(n)

# Create a function to find the largest of three numbers.

# def largest_number(a,b,c):
#     if a>b and a>c:
#         print("Largest number is ",a)
#     elif b>a and b>c:
#         print("Largest number is ",b)
#     elif c>a and c>b:
#         print("Largest number is ",c)
#     else:
#         print("Both number are equal")

# n1=int(input("Enter a number:"))
# n2=int(input("Enter a number:"))
# n3=int(input("Enter a number:"))

# largest_number(n1,n2,n3)

# Create a function to reverse a number.

# def rev_str(a):
#     strng=a[::-1]
#     print("reverse string",strng)
# n=input("Enter a string:")
# rev_str(n)

# Create a function to check whether a number is a palindrome.

# def palindrome(a):
#     strng=a[::-1]
#     if strng == a:
#         print("Its a palindrome")
#     else:
#         print("its not a palindrome")

# n=input("Enter a string: ")
# palindrome(n)



# def largest_element(a):
#     largest=a[0]
#     smallest=a[0]
#     for i in a:
#         if i > largest:
#             largest=i
#         if i < smallest:
#             smallest=i
#     print("Largest number:",largest)
#     print("smallest number: ",smallest)

# n=[23,4,2,36,1,8]
# largest_element(n)


