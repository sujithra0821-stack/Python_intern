import random

# Generate a random number between 1 and 100
number = random.randint(1, 100)

# Initialize guess variable
guess = 0

print("Guess the number between 1 and 100!")

# Loop until the correct number is guessed
while guess != number:
    guess = int(input("Enter your guess: "))

    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        print("Congratulations! You guessed the correct number.")