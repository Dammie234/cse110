# Author: Damilare Ademilare
# Year: 2026
# Program: Word Puzzle Game



print("="*70)
print("Welcome to the word guessing game!")
print("="*70)

secret_word = "mosiah"
secret_word_length = len(secret_word)
number_of_guesses = 0
guess_word = ""

print(f"Your hint is: {'_ ' * secret_word_length}")
while guess_word.lower() != secret_word:
    guess_word = input("What is your guess?\t")
    number_of_guesses += 1
    
    # check to know if the length of guess word match with the secret word
    if len(guess_word) != secret_word_length:
        print("Sorry, the guess must have the same number of letters as the secret word.")
        
    else:
        if guess_word.lower() == secret_word:
            print("Congratulations! You guessed it!")
            print(f"It took you {number_of_guesses} guesses.")
        else:
            hint = ""
            for index in range(secret_word_length):
                guess_character = guess_word[index].lower()

                if guess_character == secret_word[index]:
                    hint += guess_character.upper() + " "
                elif guess_character in secret_word:
                    hint += guess_character + " "
                else:
                    hint += "_ "

            print(f"Your hint is: {hint}")
        
        