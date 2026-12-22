import random

choices = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0
ties = 0

print("=== Rock, Paper, Scissors ===")
print("Type rock, paper, or scissors to play.")

while True:
    # Get and validate the user's choice
    user_choice = input("\nYour choice: ").strip().lower()

    if user_choice not in choices:
        print("Invalid choice. Please type rock, paper, or scissors.")
        continue

    # Randomly choose for the computer
    computer_choice = random.choice(choices)

    # Show both choices
    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    # Decide the winner
    if user_choice == computer_choice:
        print("It's a tie!")
        ties += 1
    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "scissors" and computer_choice == "paper")
        or (user_choice == "paper" and computer_choice == "rock")
    ):
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    # Show the current score
    print(
        f"Score — You: {user_score} | "
        f"Computer: {computer_score} | Ties: {ties}"
    )

    # Ask whether to play another round
    play_again = input("Play again? (yes/no): ").strip().lower()

    if play_again not in ("yes", "y"):
        break

# Display the final score
print("\n=== Final Score ===")
print(f"You: {user_score}")
print(f"Computer: {computer_score}")
print(f"Ties: {ties}")
print("Thanks for playing!")