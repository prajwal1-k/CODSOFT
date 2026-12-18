
import random

def play_game():
    choices = ["rock", "paper", "scissors"]

    user_score = 0
    computer_score = 0
    rounds = 0

    print("\n================================")
    print("   ROCK PAPER SCISSORS GAME")
    print("================================")
    print("Rules:")
    print("Rock beats Scissors")
    print("Scissors beats Paper")
    print("Paper beats Rock")

    while True:
        user_choice = input(
            "\nChoose rock, paper, or scissors: "
        ).lower().strip()

        if user_choice not in choices:
            print("Invalid choice! Try again.")
            continue

        computer_choice = random.choice(choices)

        print("\nYour choice:", user_choice)
        print("Computer choice:", computer_choice)

        # Determine the winner
        if user_choice == computer_choice:
            print("Result: It's a Tie!")

        elif (
            (user_choice == "rock" and computer_choice == "scissors")
            or
            (user_choice == "scissors" and computer_choice == "paper")
            or
            (user_choice == "paper" and computer_choice == "rock")
        ):
            print("Result: Congratulations! You Win!")
            user_score += 1

        else:
            print("Result: Computer Wins!")
            computer_score += 1

        rounds += 1

        # Display scores
        print("\n---------- SCOREBOARD ----------")
        print("Rounds Played:", rounds)
        print("Your Score:", user_score)
        print("Computer Score:", computer_score)
        print("--------------------------------")

        # Play again
        play_again = input(
            "\nDo you want to play again? (yes/no): "
        ).lower().strip()

        if play_again not in ["yes", "y"]:
            break

    print("\n========== FINAL RESULT ==========")
    print("Your Score:", user_score)
    print("Computer Score:", computer_score)

    if user_score > computer_score:
        print("Overall Winner: YOU!")
    elif computer_score > user_score:
        print("Overall Winner: COMPUTER!")
    else:
        print("Overall Result: DRAW!")

    print("\nThanks for playing!")


if __name__ == "__main__":
    play_game()
