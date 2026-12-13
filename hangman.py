import random
import platform
import subprocess

# Identifies what system or operating system the user has
system = platform.system

# Windows
if system == "Windows":
    # Opens Terminal
    subprocess.Popen(["cmd.exe"], creationflags=subprocess.CREATE_NEW_CONSOLE)

# MacOS
elif system == "Darwin":
    # Opens Terminal
    subprocess.Popen(["open", "-a", "Terminal"])

# Linux
elif system == "Linux":
    # Opens Terminal
    subprocess.Popen(["gnome-terminal"])  

hangman = [
"""
_____
|   |
|
|
|
""",
"""
_____
|   |
|   0
|
|
""",
"""
_____
|   |
|   0
|   |
|
""",
"""
_____
|   |
|   0
|   |
|  / 
""",
"""
_____
|   |
|   0
|   |
|  / \\
""",
"""
_____
|   |
|   0
|   |\\
|  / \\
""",
"""
_____
|   |
|   0
|  /|\\
|  / \\
"""
]

guessCounter = 0

# Word Bank
words = [
    "apple", "carrot", "blueberry"
]

# Creating variables for all the word data
wordtotal = len(words)
num = random.randint(0,wordtotal - 1)
random_word = words[num]
word_length = len(random_word)
lettersList = list(random_word)

print(hangman[guessCounter])

# Generating the word blanks
def generate_blanks(word):
    return ["_" for _ in word]

blanks = generate_blanks(random_word)
print(" ".join(blanks))

match = False

# Input
while guessCounter < 6:

    response = input("\nGuess a letter!\n")
    guess = response.lower()

    # Checking to see if the guess is found in the word
    for pos, letter in enumerate(lettersList):
        if guess == letter:
            # Replacing the blank with the letter that was guessed
            blanks[pos] = str(guess)
            match = True

    # Removes a guess from the max amount of guesses
    if not match:
        guessCounter += 1
        print(f"You have {6 - guessCounter} guesses left.")

    # Writing the Hangman Visual Logic
    print(hangman[guessCounter])
    print(" ".join(blanks))

    # If you reach the maximum guesses it tells you lost
    if guessCounter == 6:
        print("You Lost :(")

    # Checks if theres any blanks if not you win
    has_underscore = any("_" in word for word in blanks)
    if has_underscore == False:
        print("You Won!")
        input("Press Enter to exit...")
        break
    
    match = False


            
