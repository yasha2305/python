import random

choices = ["Rock", "Paper", "Scissors"]

computer = random.choice(choices)
player = input("Choose Rock, Paper or Scissors: ").capitalize()

print("Computer chose:", computer)

if player not in choices:
    print("Invalid choice!")
elif player == computer:
    print("It's a Tie!")
elif (player == "Rock" and computer == "Scissors") or \
     (player == "Paper" and computer == "Rock") or \
     (player == "Scissors" and computer == "Paper"):
    print("You Win! 🎉")
else:
    print("Computer Wins!")