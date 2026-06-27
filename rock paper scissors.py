import random

print("Ready to play rock paper scissors")

player_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

rounds = int(input("how many rounds would you like to play?  "))\

for i in range(rounds):

    user = input("rock, paper, scissors?  ").lower()

    if user not in choices:
        print("Invalid choice")
        continue

    computer = random.choice(choices)

    print("Round", i + 1)

    print("your choice:", user)
    print("Computer choice:", computer)

    if user == computer:
        print("Draw")

    elif user == "rock" and computer == "scissors":
        print("You win!")
        player_score += 1

    elif user == "paper" and computer == "rock":
        print("You win!")
        player_score += 1

    elif user == "scissors" and computer == "paper":
        print("You win!")
        player_score += 1

    else:
        print("Computer wins!")
        computer_score += 1

print("")
print("---------------------------------------------------")
print("")
print("Your score:", player_score)
print("Computer score:", computer_score)

if player_score == computer_score:
    print("Draw")

elif player_score > computer_score:
    print("You win!")

elif player_score < computer_score:
    print("You lose!")