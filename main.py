import random

from hangman_words import word_list, all_letters
from hangman_art import stages, logo
response = "y"
loop = True
while loop:
    chosen_word = random.choice(word_list)
    placeholder = ""
    guessed = []
    correct_guesses = []
    for position in range(len(chosen_word)):
        placeholder += "_"
    print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
    input(f"{logo}\nWelcome to Hangman! Guess the correct word before the man hangs!\nPress [enter] to continue...")
    lives = 0
    while lives == 0:
        difficulty = int(input("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\nChoose your difficulty!\n1 - easy\n2 - normal\n3 - hard\n"))
        if difficulty == 3:
            lives = 4
        elif difficulty == 2:
            lives = 6
        elif difficulty == 1:
            lives = 8
        else:
            print("\nInvalid response!")
    print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
    print(stages[lives])
    print(placeholder)

    while lives > 0:
        guess = input(f"Letters already guessed:\n{guessed}\n\nGuess a letter:\n").lower()
        if (guess in correct_guesses) or (guess in guessed):
            guess = input("Letter already guessed. Guess another!\nnote: this entry will count, even if it's invalid\n")
        elif not (guess in all_letters):
            guess = input("That's not a letter! Guess a *letter*!\nnote: this entry will count, even if it's invalid\n")

        display = ""

        for letter in chosen_word:
            if letter == guess:
                display += letter
                correct_guesses.append(letter)
            elif letter in correct_guesses:
                display += letter
            else:
                display += "_"
        print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
        if not guess in display:
            lives -= 1
            guessed.append(guess)
            print("Incorrect\n\n")

        else:
            print("Good guess!\n\n")
        print(stages[lives])
        print(display)
        if display == chosen_word:
            lives = -10
            response = input("You win! ^_^\n\n Would you like to play again?\n").lower()[0]
    if lives == 0:
        response = input(f"***************************You lose!*************************\n\n The correct word was {chosen_word}\n\nWould you like to play again?\n").lower()[0]
    if response != "y":
        loop = False

