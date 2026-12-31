# check whether its palindrome

def palindrome(a):
    rev=a[::-1]
    if rev ==a:
        print(a,"is a palindrome")
    else:
        print(a,"is not a palindrome")

word=input("Enter a word: ")
palindrome(word)