import random

def guessing_game():
    """A simple number guessing game."""
    # 1. The computer generates a random number between 1 and 100
    secret_number = random.randint(1, 100)
    guesses_taken = 0
    
    print("Hello! What is your name?")
    user_name = input()

    print(f"\nWell, {user_name}, I am thinking of a number between 1 and 100.")
    print("Can you guess what it is?")

    while guesses_taken < 10:  # Allow up to 10 guesses
        try:
            # 2. Get the user's guess
            guess = int(input("Take a guess: "))
            guesses_taken += 1

            # 3. Compare the guess to the secret number
            if guess < secret_number:
                print("Your guess is too low.")
            elif guess > secret_number:
                print("Your guess is too high.")
            else:
                # 4. The user guessed correctly
                print(f"\nGood job, {user_name}! You guessed my number in {guesses_taken} guesses!")
                return # Exit the function
        except ValueError:
            # Handle non-integer input gracefully
            print("Invalid input. Please enter a whole number.")

    # If the loop finishes without a correct guess
    print(f"\nSorry, you ran out of guesses. The number I was thinking of was {secret_number}.")

if __name__ == "__main__":
    guessing_game()

