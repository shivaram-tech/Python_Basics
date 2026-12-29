# Print numbers from 1 to 10	    for
for i in range(1,11):
    print(i)
# 2	Print numbers from 10 to 1	     while
i=10
while i>=1:
    print(i)
    i-=1
    
# 3	Print even numbers from 1 to 50	   for

for i in range(0,51,2):
    print(i)
# 4	Print odd numbers from 1 to 50	   while
i=1
while i<=50:
    print(i)
    i+=2
# 5	Print multiplication table	       for
n=int(input("Enter a number : "))
for i in range(1,11):
    mult=n*i
    print(mult)
# 6	Calculate sum of numbers from 1 to N	 while
n=int(input("Enter a number: "))
total=0
i=1
while i<=n:
    total=total+i
    i+=1
print(total)
# 7	Find factorial of a number	for
n=int(input("Enter a number: "))
fact=1
for i in range(1,n+1):
    fact=fact*i
    i+=1
print(fact)

# 8	Reverse a number	                 while
num=int(input("Enter a number: "))
rev=0
while num>0:
    digit=num % 10
    rev=rev * 10 + digit
    num=num // 10
print(rev)
