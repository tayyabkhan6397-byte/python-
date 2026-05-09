import random

print("Welcome to the hangman !!")

stages = [
'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''',  
'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
      |
      |
      |
=========

''',
'''
  +---+
  |   |
      |
      |
      |
      |
=========

''']
word_list = ["mother", "apple", "pine", "banana","bottle","garden""school","monkey","orange","pillow","window","flower","market"]

random_word = random.choice(word_list)
lenght = int(len(random_word))


# print(random_word)

placeholder = ""
for position in random_word:
    placeholder += '_'
print(f"Word to guess : {placeholder}")

chance = lenght


correct_list = []

game_over = False
lives = 6

for i in range (lives):
 
 while not game_over: 

  guess_letter_by_user = input("Guess a letter : ").lower()
 
 
  display = ""
  for letter in random_word:
     if letter == guess_letter_by_user:
        display += letter
        correct_list.append(letter)
        print(f"Your guessed letter is {guess_letter_by_user}, which is correct.")
     
     elif letter in correct_list:
        display += letter

     else:
      display += "_" 
  print("Word to guess: ",display)
  if guess_letter_by_user not in random_word:
    lives -= 1  
    print(f"Your guessed letter is {guess_letter_by_user}, but this letter is not in the word.")
    print(f"*************************lives left: {lives}/6 ***************************")

    if lives == 0:
      game_over = True
      print('You lose ')    
      
  
 
  if "_" not in display:
    print("You won! ")
    game_over = True

  print(stages[lives])



 











