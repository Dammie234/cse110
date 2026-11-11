# Program for a guess game
import random

print("="*50)
print("        GUESS GAME PROGRAM      ")
print("  Guess a number between 1 and 100")
print("="*50)

number = random.randint(1, 100)
guess_number = 0
play_again = "yes"
number_of_guess = 0
while play_again.lower() == "yes":
    while guess_number != number:
        guess_number = int(input("What is your guess?\t"))
        if guess_number < number:
            print("Lower")
            number_of_guess += 1
        elif guess_number > number:
            print("Higher")
            number_of_guess += 1
        else:  
            print("You guessed it!")
            number_of_guess += 1
            print(f"It took you {number_of_guess} guesses")  
            
    play_again = input("Would you like to play again (yes/no)?\t")

print("Thank you for playing. Goodbye.")            