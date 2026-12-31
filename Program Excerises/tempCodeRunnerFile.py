
secert_number=11
guess_number=input("Enter a number: ")
while secert_number != guess_number:
    print(guess_number,"Wrong guess! Try again")
    guess_number=input("Enter a number: ")
    
print("Congratulation you guessed correct number")