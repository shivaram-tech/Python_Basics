
# Create a while loop that asks the user to guess a sceret number and countinues until the correct number
# Tools Used

secert_number=11
guess_number=int(input("Enter a number: "))
while guess_number != secert_number:
    print("Wrong guess! Try again")
    guess_number=int(input("Enter a number: "))

print("Congratulation you guessed correct number")