"""
STRUCTURE OF GAME!!!!!
taking input from the user = rock,paper,sciccors
computer choice = random

CASES:1
(ROCK)
ROCK = ROCK then tie
rock = paper then paper wins
rock = sciccors then rock wins 

CASES:2
(PAPER)
paper = paper then tie
paper = rock then paper wins
paper = sciccors then sciccors wins

CASES:3
(SCICCORS)
sciccors = sciccors then tie
sciccors = paper then sciccors wins
sciccors  = rock then rock wins

!!!!!

"""
print(" Welcome To The RPS Games !!!")

items_list = ["rock","paper","sciccors"]
you = input("enter your move:(Rock/Paper/Sciccors)=")
import random
computer_choice = random.choice(items_list)
print(computer_choice)

if computer_choice == you:
    print("same move , match tie!!!")
elif computer_choice == "rock":
    if you == "paper":
        print("paper can cover rock,so you wins!!!")
    else:
        print("rock can break it,so computer wins!!!")
elif computer_choice == "paper":
    if you == "rock":
        print("paper can cover it, so computer wins!!!")
    else:
        print("Sciccor can cut it , so you wins !!!")

elif computer_choice == "sciccors":
    if you == "paper":
        print("sciccor can cut it, so computer wins !!!")
    else:
        print("rock can break it ,so you wins !!!")


    


