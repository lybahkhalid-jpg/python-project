print("Hello! Welcome to Hangman! you will be playing against the Word Master! Goodluck!") #welcome message to begin the game

import random 

words = [
    "elephant", "apple",  "giraffe", "kangaroo", "penguin", "alligator", "chimpanzee",
    "dolphin", "rhinoceros", "octopus", "hamster",
    "pizza", "pancake", "spaghetti", "avocado", "croissant", "sushi",
    "chocolate", "strawberry", "lasagna", "popcorn",
    "brazil", "canada", "egypt", "australia", "germany", "india",
    "france", "japan", "kenya", "mexico",
    "computer", "notebook", "bicycle", "airplane", "umbrella", "backpack",
    "telescope", "microscope", "telephone", "guitar",
    "beautiful", "mysterious", "dangerous", "curious", "brilliant",
    "friendly", "helpful", "thoughtful", "adventurous", "creative"
]

#Draw out the hangman images   

hangman_art = {
    0: (
        "       ",
        "       ",
        "       ",
        "       ", 
        "       ",
        "       ",
        "       "
    ),
    1: (
        "  +---+",
        "  |   |",
        "      |",
        "      |",
        "      |",
        "      |",
        "========="
    ),
    2: (
        "  +---+",
        "  |   |",
        "  o   |",
        "      |",
        "      |",
        "      |",
        "========="
    ),
    3: (
        "  +---+",
        "  |   |",
        "  o   |",
        "  |   |",
        "      |",
        "      |",
        "========="
    ),
    4: (
        "  +---+",
        "  |   |",
        "  o   |",
        " /|   |",
        "      |",
        "      |",
        "========="
    ),
    5: (
        "  +---+",
        "  |   |",
        "  o   |",
        " /|\\  |",
        "      |",
        "      |",
        "========="
    ),
    6: (
        "  +---+",
        "  |   |",
        "  o   |",
        " /|\\  |",
        " /    |",
        "      |",
        "========="
    ),
    7: (
        "  +---+",
        "  |   |",
        "  o   |",
        " /|\\  |",
        " / \\  |",
        "      |",
        "========="
    )
}

#Function 1- shows how many hangman drawings are going to be drawn out depending on the wrong guesses
def display_man(Wrong_guesses):
    print("*******************")
    for line in hangman_art[Wrong_guesses]:
        print(line)
    print("*******************")

#Function 2- the hint shows the current correct words that are guessed 
def display_hint(hint):
    print(" ".join(hint))

#Function 3- Displays the full answer at the end of the game 

def display_answer(answer):
    print(" ".join(answer))

#Functin 4- This code is the main function of the game. there is a scorebaord to keep track too.  

def main():
    # Scoreboard to keep track statistics
    you_score = 0
    word_master_score = 0

    while True:  # first loop whereby a random word is chosen by the word master and _ is displayed to help guess. This is the main loop that keeps running
        answer = random.choice(words) #random word is chosen by computer
        hint = ["_"] * len(answer) #display of hints via _
        Wrong_guesses = 0 #since its the start of the game- there are no wrong guesses
        guessed_letters = set() #makes sure same letters arent guessed again
        is_running = True  # this makes sure the game keeps running until another round is reached 

        while is_running: #second loop - shows current status of the game 
            display_man(Wrong_guesses)
            display_hint(hint)
            print(f"SCOREBOARD -> You: {you_score} | Word Master: {word_master_score}")  #this shows current score
            guess = input("Enter a letter: ").lower()

            if len(guess) != 1 or not guess.isalpha(): #this makes sure that only a letter is an input 
                print("invalid input")
                continue

            if guess in guessed_letters: #prevents repitition of a letter and lets the player know
                print(f"{guess} is already guessed")
                continue

            guessed_letters.add(guess)

            if guess in answer: #this keeps track of wrong entries which then correspond to the production of hangman 
                for i in range(len(answer)):
                    if answer[i] == guess:
                        hint[i] = guess
            else:
                Wrong_guesses += 1

            if "_" not in hint: #once the _ are no longer there, it means player has guessed correct. _ have been converted to letters. 
                display_man(Wrong_guesses)
                display_answer(answer)
                print("YAY!YOU WIN!")
                you_score += 1    #players score goes up            
                is_running = False

            elif Wrong_guesses >= len(hangman_art) - 1: #
                display_man(Wrong_guesses)
                display_answer(answer)
                print("HAHA YOU LOSE! THE WORD MASTER WON!")
                word_master_score += 1         # Word Master's score increases
                is_running = False

        # need show scoreboard after each round
        print(f"\nSCOREBOARD -> You: {you_score} | Word Master: {word_master_score}\n")


        while True: #third loop responsible for playing again 
            again = input("Play again? (y/n): ").strip().lower()
            if again in ("y", "yes"):
                break  # play again
            elif again in ("n", "no"):
                print(f"Final Score -> You: {you_score} | Word Master: {word_master_score}")
                print("Thought so, Goodbye!")
                return  # exits main()
            else:
                print("Please enter only 'y' or 'n'.") #you can only input y or n to either play game or quit.


if __name__ == "__main__":
    main()
