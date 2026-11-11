# Program to take in inputs for a clever stories
print()
print("==========================================")
print(" WELCOME TO THE CLEVER STORY!")
print("==========================================")
print()
print("Please enter the following information:")
print()
# variable for the inputs
name = input('your full name: ')
adjective = input('adjective: ')
animal = input('animal: ')
verb_1 = input('verb: ')
exclamation = input('exclamation: ')
verb_2 = input('verb: ')
verb_3 = input('verb: ')

# decide to use a or an
vowel_letters = "aeiou"
if animal[0].lower() in vowel_letters:
    animal_article = "an"
else:
    animal_article = "a"

if adjective[0].lower() in vowel_letters:
    adjective_article = "an"
else:
    adjective_article = "a"


print()
print('Your story is:')
print()

# store the story in a variable
story = f'I am {name}, the other day, I was really in trouble. It all started when I saw {adjective_article} \n{adjective} {animal} {verb_1} down the hallway. "{exclamation.capitalize()}!" I yelled. But all \nI could think to do was to {verb_2} over and over. Miraculously, \nthat caused it to stop, but not before it tried to {verb_3} \nright in front of my family.'

# display the story with the inputs
print(story)


# Description of the creatitivity that was addedd to the program is stated below:
# 1. I was able to include name to the program, the program now has an imput for name, where it request for the name of the user and include it to the story
# 2. I was able to include an if statment to decide if to use a or an to the noun (animal). I was able to get the first letter of the noun (animal), if the first letter is in the vowels, use an and if not use a