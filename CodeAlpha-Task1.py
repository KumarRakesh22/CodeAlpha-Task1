import random

def hangman():
    words = ['python', 'hangman', 'code', 'alpha', 'project']
    word = random.choice(words)
    guessed = ['_'] * len(word)
    attempts = 6
    guessed_letters = []

    print("🎯 Welcome to Hangman!")
    print("Guess the word one letter at a time.")
    print("You have 6 incorrect attempts. Let's start!\n")

    while attempts > 0 and '_' in guessed:
        print("Word:", ' '.join(guessed))
        print("Guessed letters:", ', '.join(guessed_letters))
        guess = input("Enter a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("❌ Invalid input. Please enter one letter.\n")
            continue

        if guess in guessed_letters:
            print("⚠ You already guessed that letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✅ Correct guess!\n")
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
        else:
            attempts -= 1
            print(f"❌ Incorrect! {attempts} attempts left.\n")

    if '_' not in guessed:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("💀 Game over! The word was:", word)

hangman()