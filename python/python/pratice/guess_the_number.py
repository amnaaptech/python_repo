import random

a = random.randint(1, 100)
score = 100
user_input = None  

while user_input != a:
    # Get user input and convert to integer
    user_input = int(input("Enter the Number: "))
    
    if user_input == a:
        print("Congratulations: you guessed the correct number!")
        print(f"You guessed the actual number in {100 - score + 1} attempts")
    elif user_input > a and user_input <= 100:
        print("Your number is greater than the actual number")
        score -= 1
    elif user_input < a and user_input >= 1:
        print("Your number is smaller than the actual number")
        score -= 1
    else:
        print("Enter a number between 1 to 100")
