import random

def play_rock_paper_scissors():
    """
    Plays single round of rock, paper, scissors with user.
    """
choices = ["rock", "paper", "scissors"]

# Added input validation for user with validation
while True:
    user_choice = input("Enter your choice (rock, paper, or scissors): ").lower()
    if user_choice in choices:
        break
    else:
        print("Input not valid. Please choose 'rock', 'paper', or 'scissors'.")
        

computer_choice = random.choice(choices)

# Choices Displayed
print("Your choice: {user_choice}")
print("Computer's choice: {computer_choice}")

# Logic and outcomes
if user_choice == computer_choice:
    print("It's a tie!")
elif (user_choice == 'rock' and computer_choice == 'scissors') or \
     (user_choice == 'scissors' and computer_choice == 'paper') or \
     (user_choice == 'paper' and computer_choice == 'rock'):
    print("You win!")
else:
    print("You lose.")