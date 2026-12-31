num1=int(input("Enter a number: "))
num2=int(input("Enter a number: "))
num3=int(input("Enter a number: "))

if num1>num2 and num1>num3:
    print("Largest number is:",num1)
elif num2>num1 and num2>num3:
    print("Largets number is:",num2)
elif num3>num2 and num3>num1:
    print("Largest number is:",num3)
else:
    print("All are equal")
