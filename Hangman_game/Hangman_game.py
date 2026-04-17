import random

print("Welcome to Hangman - Word Guess Game!")

words = ["python", "hangman", "programming", "data", "science"]
secret_word = random.choice(words)
display_word = ["_"] * len(secret_word)
attempts = 6
guessed_letters = []

while attempts > 0 and "_" in display_word:
    print("\nWord:", " ".join(display_word))
    print("Attempts left:", attempts)
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input. Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        for i, letter in enumerate(secret_word):
            if letter == guess:
                display_word[i] = guess
        print("Good guess!")
    else:
        attempts -= 1
        print("Wrong guess!")
