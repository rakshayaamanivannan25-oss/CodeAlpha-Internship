import random

words = ["python", "college", "laptop", "internship", "coding"]
word = random.choice(words)
guessed = ["_"] * len(word)
tries = 6
guessed_letters = []

print("Welcome to Hangman Game!")
print(" ".join(guessed))

while tries > 0 and "_" in guessed:
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1:
        print("Please enter only one letter!")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        tries -= 1
        print(f"Wrong! You have {tries} chances left!")

    print(" ".join(guessed))
    print("Guessed letters:", guessed_letters)

if "_" not in guessed:
    print(f"You won! The word was: {word}")
else:
    print(f"You lost! The word was: {word}")
