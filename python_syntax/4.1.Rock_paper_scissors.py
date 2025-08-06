
####Basic

print("rock")
print("paper")
print("scissors")

# choice1 = input("enter player 1's choice: ")
# print("NO CHEATING\n" * 20)
# choice2 = input("enter player 2's choice: ")


# if choice1 == choice2:
#     print("Draw")
# elif choice1 == "rock":
#     if choice2=="scissors":
#         print("player 1 wins")
#     elif choice2=="paper":
#         print("player 2 wins")
# elif choice1 == "paper":
#     if choice2 == "rock":
#         print("player 1 wins")
#     elif choice2 == "scissors":
#         print("player 2 wins") 
# elif choice1 == "scissors":
#     if choice2 == "paper":
#         print("player 1 wins")
#     elif choice2 == "rock":
#         print("player 2 wins")
# else: 
#     print("something went wrong")


## computer as opponent ###################

import random

winning_score = 3
computer_wins = 0
player_wins = 0

while computer_wins < winning_score and computer_wins < winning_score: 
    player = input("Enter yout input: ").lower() 
    if player=="quit" or player=="q":         #if  we want to quit
        break

    rand_num = random.randint(0,2)            #converting rand to rock, paper, scissors
    if rand_num==0:
        computer = "rock"
    elif rand_num == 1:
        computer = "paper"
    else:
        computer = "scissors"

    print(f"computer plays {computer}")
    if player == computer:
        print("Draw")
    elif player == "rock":
        if computer=="scissors":
            print("player  wins")
            player_wins+=1
        elif computer=="paper":                # else o use kora jabe ekhane
            print("computer wins")
            computer_wins+=1
    elif player == "paper":
        if computer == "rock":
            print("player  wins")
            player_wins+=1
        elif computer == "scissors":
            print("computer wins")
            computer_wins+=1 
    elif player == "scissors":
        if computer == "paper":
            print("player wins")
            player_wins+=1
        elif computer == "rock":
            print("computer wins")
            computer_wins+=1
    else: 
        print("something went wrong")

if player_wins > computer_wins:
    print("Congrats, player wins")
elif player_wins < computer_wins:
    print("Oh no! The computer won")
else:
    print("Tie!")
    

print(f"Final score: Player: {player_wins} Computer: {computer_wins}")




