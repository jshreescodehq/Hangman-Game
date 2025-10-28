import random

words = ["python", "machine", "learning", "artificial", "intelligence", "hangman"]  # List of words to choose from
word = random.choice(words)  # Randomly select a word
guessed_letters = []
attempts = 6
print("Welcome to Hangman Game!")
print("_ " * len(word))

while attempts > 0:
    guess = input("\nEnter a letter: ").lower()
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        attempts -= 1
        print(f"Wrong guess! Attempts left: {attempts}")
    else:
        print("Good guess!")

    # Display the current guessed word
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    print(display)

    # Check if the player has guessed the word
    if "_" not in display:
        print("\n🎉 Congrats! You guessed the word:", word)
        break

if attempts == 0:
    print("\n❌ Game Over! The word was:", word)
