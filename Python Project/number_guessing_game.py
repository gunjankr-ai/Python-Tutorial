# Generate a random number
# Loop
# Ask the user to make a guess
# If not a valid number
# Print an error 
# if number < guess
# print too low
# if number > guess
# print too high
# elseprint well done


import random
number_to_guess = random.randint(1,100)
while True:
    try:
        guess = int(input("Guess the numberbetween 1 to 100: "))

        if guess < number_to_guess:
            print("Too low")
        elif guess > number_to_guess:
            print("Too High")
        else:
            print("Congratulations! You guessed the number.")
            break
    except ValueError:
        print("Please enter a valid number")