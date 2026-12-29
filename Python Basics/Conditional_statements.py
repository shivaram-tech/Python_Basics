# Conditional Statements

# 1. Check whether a number is positive or negative.
num=int(input("Enter a number: "))
if num>0:
    print("positive")
else:
    print("negative")

# 2. Check whether a number is even or odd.
num=int(input("Enter a number: "))
if num % 2==0:
    print("Even")
else:
    print("odd")
# 3. Find the largest of two numbers.
n1=int(input("Enter a First number: " ))
n2=int(input("Enter a second number: "))
if n1>n2:
    print("Largest number is :",n1)
elif n2>n1:
    print("Largest number is:",n2 )
else:
    print("Two number are equal")

# 4. Find the largest of three numbers.
n1=int(input("Enter a First number: " ))
n2=int(input("Enter a second number: "))
n3=int(input("Enter a second number: "))
if n1>n2 and n1>n3:
    print("Largest number is :",n1)
elif n2>n1 and n2>n3:
    print("Largest number is:",n2 )
elif  n3>n1 and n3>n1:
    print("Largest number is:",n3)
else:
    print("All numbers are equal")
# 5. Check whether a person is eligible to vote.
person_age=int(input("Enter the age: "))
if person_age>=18:
    print("The person eligible for vote")
else:
    print("The person is not eligible for vote")

# 6. Check whether a year is a leap year.
year=int(input("Enter a year:"))
if year % 400 ==0:
    print("Its a leap year:",year)
elif year %100==0:
    print("Its a not leap year:",year)
elif year %4==0:
    print("Its a leap year:",year)
else:
    print("Its not a leap year:",year)

# 7. Check whether a character is a vowel or consonant.

alphabets=input("Enter a alphabet: ")
if alphabets .lower() in "aeiou":
    print("Entered Alphabet is vowle")
else:
    print("Entered Alphabet is consonent")