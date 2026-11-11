# Author: Damilare Ademilare
# Year: 2026
# Program: Word Puzzle Game

# Description:
# This program is a word guessing game where the player tries to guess 
# a secret word by entering multiple guesses. The program continues to 
# ask the player for a guess until the correct secret word is entered. 
#
# After each incorrect guess, the program provides a hint: 
# - An underscore (_) means the letter is not in the secret word. 
# - A lowercase letter means the letter is in the secret word, but it 
# is in the wrong position. 
# 
# - An uppercase letter means the letter is in the correct position. 
# 
# The program also checks that every guess has the same number of 
# letters as the secret word and keeps track of the number of guesses. 
# The game ends when the player correctly guesses the secret word.
# 
# For creativity, at the display if the guess is right, the program uses
# the number of guesses to determing if it is an amazing, excellent, good job 
# or got it response. It also uses guess (singular) if it was 1 and plural if 
# more than 1


print("=" * 70) 
print("Welcome to the Word Guessing Game!") 
print("=" * 70)

play_again = "yes"

# The secret word that the player needs to guess.
secret_word = "mosiah"

# Find the number letters in the secret word
secret_word_length = len(secret_word)

# Find the number of letters in the secret word.
number_of_guesses = 0

# Store the player's current guess.
guess_word = ""
        
print(f"Your hint is: {'_ ' * secret_word_length}")
while guess_word.lower() != secret_word:
    guess_word = input("What is your guess?\t")
    # count the number of guesses
    number_of_guesses += 1
    
    # check to know if the length of guess word match with the secret word
    if len(guess_word) != secret_word_length:
        print("Sorry, the guess must have the same number of letters as the secret word.")
        
    else:
        # Check if the player guessed the secret word correctly.
        if guess_word.lower() == secret_word:
            print("Congratulations! You guessed it!")
            if number_of_guesses == 1:
                print(f"It took you {number_of_guesses} guess.")
            else:    
                print(f"It took you {number_of_guesses} guesses.")
            if number_of_guesses == 1:
                print("Amazing! You got it on your first guess!")
            elif number_of_guesses <= 3:
                print("Excellent! You are a great word detective!")  
            elif number_of_guesses <= 5:
                print("Good job! You figured it out!")
            else:
                print("You got it! Keep practicing and you will get faster!")          
        else:
            hint = ""
            # Check each letter in the player's guess.
            for index in range(secret_word_length):
                guess_character = guess_word[index].lower()

                # The letter is in the correct position.
                if guess_character == secret_word[index]:
                    hint += guess_character.upper() + " "
                # The letter exists in the word but is in the wrong position.
                elif guess_character in secret_word:
                    hint += guess_character + " "
                # The letter does not exist in the secret word.
                else:
                    hint += "_ "

            # Display the hint for the player's current guess.
            print(f"Your hint is: {hint}")        