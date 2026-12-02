import random


print("WELCOME TO THE NUMBER GUESSING GAME (1-9)")

computer_number = random.randint(1, 9)
user_guess = int(input("Enter your guess: "))


if computer_number == user_guess:
    print("Congrats! You guessed it right.")

elif computer_number % 2 == 0 and user_guess % 2 == 0:
    print("You are on the correct track because both numbers are even.")

elif computer_number % 2 != 0 and user_guess % 2 != 0:
    print("You are on the right track because the number is odd.")

else:
    print("Sorry, your guess was wrong.")


result = {
    "your_choice": user_guess,
    "computer_choice": computer_number
}

print(
    f"Computer's number: {computer_number} | "
    f"Your guess: {user_guess}"
)


