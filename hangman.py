from wonderwords import RandomWord
from hangmanAscii import hangman

r = RandomWord()
wrong_guesses = 0

myWord = r.word()

# create a list of underscores
display = ["_"] * len(myWord)

print(" ".join(display))

while wrong_guesses < 7:
    guessLetter = input("Make your guess: ").lower()

    if len(guessLetter) != 1 or not guessLetter.isalpha():
        print("ERROR: enter a single letter.")
        continue

    if guessLetter in myWord:
        # reveal correct letters
        for idx, letter in enumerate(myWord):
            if letter == guessLetter:
                display[idx] = guessLetter

        print(" ".join(display))

        if "_" not in display:
            print("You won!")
            break
    else:
        wrong_guesses += 1
        print(hangman[wrong_guesses])

        if wrong_guesses == 7:
        
            print("You lose! The word was", myWord)