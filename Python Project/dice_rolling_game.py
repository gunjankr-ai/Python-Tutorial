# Loop
# Ask Roll the Dice?
# If user enter.yes
# Generate two random number
# Print then
# If user enter . n
# Print thank you message
# Terminate 
# Else 
# Print invalid choice

import random
while True:
    choice = input("Roll the dice? (y/n): ").lower()
    if choice == "y":
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        print(f'({die1}, {die2})')
    elif choice == "n":
        print("Thank for Playing!")
        break
    else:
        print("Invalid choice!")


