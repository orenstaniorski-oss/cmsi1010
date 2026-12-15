import random

secret_number = random.randint(1,1000)
playing = True
guess_count = 1

print("I chose a random number between 1-1000. Guess the number. You can type 'bye' or 'exit' to quit. ")

while playing:
    guess = input("What is your guess? ").lower().strip()
    if guess in ["bye","exit"]:
        print("Goodbye!")
        break 
    try:
        number_guessed = int(guess)
    except ValueError:
        print("Please enter a valid number")
        continue 

    if number_guessed == secret_number:
        print(f"Congratulations! You guessed the number in 1 guess!" if guess_count == 1 else f"Congratulations! You guessed the number in {guess_count} guesses!")
        secret_number = random.randint(1,1000)
        guess_count = 1
        continue 
    elif number_guessed > secret_number:
        print("Too high!")
        guess_count += 1
    else:
        print("Too low!")
        guess_count += 1


