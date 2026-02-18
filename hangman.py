import random
words = ["apple", "banana", "grapes", "orange", "mango"]
secret_word = random.choice(words)

display = []
for letter in secret_word:
    display.append("_")

chances = 6
guessed_letters = []

print("Welcome to Hangman Game!")

while chances > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    print("Chances left:", chances)

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess
    else:
        print("Wrong guess!")
        chances -= 1

if "_" not in display:
    print("\nCongratulations! You guessed the word:", secret_word)
else:
    print("\nYou lost! The word was:", secret_word)