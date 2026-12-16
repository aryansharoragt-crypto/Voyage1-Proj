import random

Eel = True

def generate_random_number():
    return random.randint(1,100)

real_number = generate_random_number()

while Eel:
    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
            if 1<=guess<=100:
                break
            else:
                print("Invalid input. Please enter a valid number.")
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    print(f"You guessed: {guess}")

    if guess == real_number:
        print("Congratulations! You guessed the correct number.")
        Eel1 = input("do you wanna play again? (yes/no): ").lower()
        if Eel1 == "yes":
            Eel = True
        else:
            Eel = False
        real_number = generate_random_number()
    elif guess < real_number:
        print("Your guess was too low, try again.")
    else:
        print("Your guess was too high, try again.")

