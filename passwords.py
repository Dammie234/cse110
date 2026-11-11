# Program to check the strength of a password based on dictionary words, common passwords, length, and complexity
# Creativity: After analyzing common password weaknesses, this program suggests improvements to enhance security
# Author: Damilare Adewunmi
# Year: 2026

import string
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parent
DICTIONARY = DIRECTORY / "wordlist.txt"
COMMON_PASSWORDS = DIRECTORY / "toppasswords.txt"


def word_in_file(word, filename, case_sensitive=False):
    if not case_sensitive:
        word = word.casefold()

    with open(filename, encoding="utf-8-sig") as file:
        for line in file:
            entry = line.rstrip("\r\n")
            if not case_sensitive:
                entry = entry.casefold()
            if word == entry:
                return True
    return False


def word_has_character(word, character_list):
    return any(character in character_list for character in word)


def word_complexity(word):
    character_lists = (
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        string.punctuation,
    )
    return sum(word_has_character(word, characters) for characters in character_lists)


def password_strength(password, min_length=10, strong_length=16):
    if word_in_file(password, DICTIONARY):
        print("Password is a dictionary word and is not secure.")
        return 0
    if word_in_file(password, COMMON_PASSWORDS, case_sensitive=True):
        print("Password is a commonly used password and is not secure.")
        return 0
    if len(password) < min_length:
        print("Password is too short and is not secure.")
        return 1
    if len(password) >= strong_length:
        print("Password is long, length trumps complexity this is a good password.")
        return 5
    return 1 + word_complexity(password)

def suggest_improvements(password):
    suggestions = []
    if not word_has_character(password, string.ascii_uppercase):
        suggestions.append("add an uppercase letter")
    if not word_has_character(password, string.digits):
        suggestions.append("add a digit")
    if not word_has_character(password, string.punctuation):
        suggestions.append("add a symbol")
    return suggestions

def main():
    while True:
        try:
            password = input("Enter a password (q to quit): ")
        except EOFError:
            print()
            break
        if password.lower() == "q":
            break
        strength = password_strength(password)
        print(f"Password strength: {strength}/5")
        improvements = suggest_improvements(password)
        if improvements:
            print("Suggestions to improve your password:")
            for suggestion in improvements:
                print(f"- {suggestion}")


if __name__ == "__main__":
    main()
