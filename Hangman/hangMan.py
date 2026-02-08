import random

word_list = ["Radha", "Sriji", "Kanha", "Gopi", "Yashoda", "Vasudev", "Nand", "Brij", "Vrindavan", "Mathura"]
secret_word = random.choice(word_list).lower()

stages = [
    '''
      +---+
      |   |
          |
          |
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
     /|   |
          |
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
     / \  |
          |
    =========
    '''
]

display = ["_" for _ in secret_word]
lives = 6
guessed_letters = []
print("Welcome to Hangman Game! Guess the word ")
print(stages[0])
print(" ".join(display))
game_over = False
while not game_over:
    guessed_letter = input("Guess a letter: ").lower()

    if guessed_letter in guessed_letters:
        print("You already guessed that letter.")
        continue
    guessed_letters.append(guessed_letter)

    for position in range(len(secret_word)):
        if secret_word[position] == guessed_letter:
            display[position] = guessed_letter

    print(" ".join(display))

    if guessed_letter not in secret_word:
        lives -= 1
        print(f"You guessed {guessed_letter}, that's not in the word. You lose a life.")
        print(stages[6 - lives])

        if lives == 0:
            game_over = True
            print("You lose.")

    if "_" not in display:
        game_over = True
        print("You win.")