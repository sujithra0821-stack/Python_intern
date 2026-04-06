import time

# Get range from user
start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

# Generate a pseudo-random number (without using random module)
number = int(time.time() % (end - start + 1)) + start

guess = 0

print(f"Guess the number between {start} and {end}!")

while guess != number:
    guess = int(input("Enter your guess: "))

    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        print("Congratulations! You guessed it right!")
