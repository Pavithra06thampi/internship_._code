import random

def generate_number():
    return random.randint(1, 100)

def get_user_guess():
    return int(input("Enter your guess: "))

def check_guess(secret, guess):
    if guess < secret:
        return "Too low! Try again."
    elif guess > secret:
        return "Too high! Try again."
    else:
        return "correct"

def play_game():
    secret_number = generate_number()
    print("Welcome to the Number Guessing Game!")
    print("Guess a number between 1 and 100")

    while True:
        guess = get_user_guess()
        result = check_guess(secret_number, guess)

        if result == "correct":
            print("🎉 Correct! You guessed the number!")
            break
        else:
            print(result)

play_game()
