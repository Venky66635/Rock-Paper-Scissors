# rock_paper_scissors.py

import random

choices = ["rock", "paper", "scissors"]

def get_winner(user, computer):
    if user == computer:
        return "Tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "User"
    else:
        return "Computer"

def main():
    user_score = 0
    computer_score = 0

    while True:
        user = input("Choose rock, paper, or scissors: ").lower()
        if user not in choices:
            print("Invalid choice.")
            continue

        computer = random.choice(choices)
        print("Computer chose:", computer)

        winner = get_winner(user, computer)

        if winner == "User":
            print("You win!")
            user_score += 1
        elif winner == "Computer":
            print("You lose!")
            computer_score += 1
        else:
            print("It's a tie!")

        print(f"Score -> You: {user_score} | Computer: {computer_score}")

        again = input("Play again? (y/n): ").lower()
        if again != "y":
            break

if __name__ == "__main__":
    main()
