# randomly check number 

secret_number = 7
while True:
    guess = int(input("Guess the number: "))
    if guess == secret_number:
        print("Congratulations! You guessed the number.")
        break
    elif guess < secret_number:
        print("Try a greater number.")
    else:
        print("Try a smaller number.")

# user input to set the secret number
"""
secret_number = int(input("Enter the secret number:"))
while True:
    guess = int(input("Guess the number: "))
    if guess == secret_number:
        print("Congratulations! You guessed the number.")
        break
    elif guess < secret_number:
        print("Try a greater number.")
    else:
        print("Try a smaller number.")
"""
