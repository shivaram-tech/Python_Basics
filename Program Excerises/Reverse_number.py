# Reverse the number

num=int(input("Enter a number: "))
rev=0
while num>0:
    digit=num % 10  # reminder 4
    rev= rev *10 + digit  # 0*10 +4 =4
    num=num // 10  # 1234 // =123
print(rev)  #4321


