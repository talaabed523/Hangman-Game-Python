import random

countriesLevel1 = ["canada", "brazil", "china", "india", "japan"]
animalsLevel1 = ["cat", "dog", "bunny", "lion", "bear"]

countriesLevel2 = ["norway", "greece", "sweden", "mexico", "turkey"]
animalsLevel2 = ["elephant", "dolphin", "giraffe", "flamingo", "squirrel"]

countriesLevel3 = ["kazakhstan", "azerbaijan", "montenegro", "kyrgyzstan", "liechtenstein"]
animalsLevel3 = ["chameleon", "armadillo", "platypus", "hippopotamus", "orangutan"]


print("Hello! Welcome to this simple hangman game.\nRules are simple: guess the word correctly before attempts are done.")
LevelChosen = input("Choose your difficulty:\n- Easy\n- Medium\n- Difficult\nChoose: ")

theme = "none"
if (LevelChosen == "Easy"):
    random_array = [countriesLevel1, animalsLevel1]
    word_bank = random.choice(random_array)
    word = random.choice(word_bank)

    if (word_bank == countriesLevel1):
        theme = "Countries"
    else:
        theme = "Animals"
elif (LevelChosen == "Medium"):
    random_array = [countriesLevel2, animalsLevel2]
    word_bank = random.choice(random_array)
    word = random.choice(word_bank)

    if (word_bank == countriesLevel2):
        theme = "Countries"
    else:
        theme = "Animals"
elif (LevelChosen == "Difficult"):
    random_array = [countriesLevel3, animalsLevel3]
    word_bank = random.choice(random_array)
    word = random.choice(word_bank)

    if (word_bank == countriesLevel3):
        theme = "Countries"
    else:
        theme = "Animals"
else:
    print("You chose an invalid option.")
    exit 

print("Theme chosen is ", theme, ". Enjoy and goodluck :)\n")

HangMan_Stages = [
    """
    +---+
    |   |
        |
        |
        |
        |
    ========== """,

    """
    +---+
    |   |
    O   |
        |
        |
        |
    ========== """,

    """
    +---+
    |   |
    O   |
    |   |
        |
        |
    ========== """,

    """
    +---+
    |   |
    O   |
   /|   |
        |
        |
    ========== """,

    """
    +---+
    |   |
    O   |
   /|\  |
        |
        |
    ========== """,

    """
    +---+
    |   |
    O   |
   /|\  |
   /    |
        |
    ========== """,

    """
    +---+
    |   |
    O   |
   /|\  |
   / \  |
        |
    ========== """,
]

guessedWord = ["_"] * len(word)
attempts = len(HangMan_Stages) - 1
HangMan_level = 0

while attempts > 0 and HangMan_level < len(HangMan_Stages):
    print(HangMan_Stages[HangMan_level])

    print("\nCurrent word: " + " ".join(guessedWord))
    guess = input("Guess a letter: ")

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessedWord[i] = guess
        print("Great Guess!")
    else:
        attempts -= 1
        print("Wrong guess! Attempts: " + str(attempts))
        HangMan_level += 1
        
    if "_" not in guessedWord:
        print("\nCongratulations!! You guessed the word: " + word)
        break


if attempts == 0 and "_" in guessedWord:
    print(HangMan_Stages[HangMan_level])
    print("\nYou've run out of attempts! The word was: " + word)