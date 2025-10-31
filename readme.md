
# 🕹️ Hangman Game (Python)

## 📘 Introduction

The purpose of this project is to create a playable game of **Hangman** in Python.  
The game allows a limited number of incorrect guesses before it ends.  
It is repeatable, allowing the player to either **play again** or **quit**, and features a **scoreboard** that tracks wins across rounds.

---

## ⚙️ Requirements

- **Python 3.8+**
- **GitHub Repository:**  
  [https://github.com/lybahkhalid-jpg/cohort17_rockborne_Hangman_project.git](https://github.com/lybahkhalid-jpg/cohort17_rockborne_Hangman_project.git)

This repository contains both the Python game code and this README file.

---

## ▶️ How to Run

1. Locate your Python file:
/Users/lybah/Desktop/Rockborne/python project/lybahkhalidbhatti_hangman_.py
2. Open the project in **Visual Studio Code (VS Code)**.
3. Run the program from the **Terminal** (not the Output window).

---

## 🎮 How to Play

1. When you run the code, this message will appear:
Hello! Welcome to Hangman! You will be playing against the Word Master! Goodluck!
2. Input **one letter at a time** where it says:
Enter a letter:
3. As you continue, either the **word** or the **hangman** will start to build depending on your guesses.

4. When the round ends, the **scoreboard** updates, and you’ll be asked whether to **play again** or **quit**.


---

## 🧩 Main Code Components

### 🧱 Hangman Dictionary

The dictionary `hangman_art` stores each stage of the hangman drawing.  
Each key represents how many wrong guesses have been made — the higher the number, the more complete the drawing.

```python
hangman_art = {
 0: ("       ", 
     "       ", 
     "       ", 
     "       ", 
     "       ", 
     "       ", 
     "       "),
 1: ("  +---+", 
     "  |   |", 
     "      |", 
     "      |", 
     "      |", 
     "      |", 
     "========="),
 2: ("  +---+", 
     "  |   |", 
     "  o   |", 
     "      |", 
     "      |", 
     "      |", 
     "========="),
 ...
}
📊 Game Display Functions
These functions show the current game status and reveal the word at the end:
def display_hint(hint):
    """Display the player's current progress (e.g. '_ a _ e')."""
    print(" ".join(hint))

def display_answer(answer):
    """Reveal the full word at the end of the game."""
    print(" ".join(answer))
🔁 Main Game Logic
The main loop ensures that:
A random word is selected each round.
Underscores (_) represent missing letters.
Guessed letters are tracked.
Incorrect guesses update the hangman.
The player can play again or quit at the end.
🔄 Game Loops
Main Loop: Keeps the game running for multiple rounds.
Round Loop: Handles letter guessing, input validation, and win/loss checks.
Replay Loop: Ensures only y or n responses when asking to play again.
🧮 Scoreboard
Each round, the scoreboard updates like this:
SCOREBOARD -> You: 1 | Word Master: 0
If you win, your score increases by 1.
If you lose, the Word Master’s score increases by 1.
After each round, you’ll be asked if you’d like to play again.
On exit, the final scoreboard is displayed.
🧠 Game Flow Summary
Step	Description
1️⃣	Display welcome message
2️⃣	Select random word
3️⃣	Show underscores (_) as hints
4️⃣	Player enters a letter
5️⃣	Update hangman or hint
6️⃣	Check for win/loss
7️⃣	Update scoreboard
8️⃣	Ask to play again

🧾 Example Output
Hello! Welcome to Hangman! you will be playing against the Word Master! Goodluck!

_ _ _ _ _
Enter a letter: a
_ a _ _ _
Enter a letter: e
_ a _ e _
Enter a letter: t
YAY! YOU WIN!

SCOREBOARD -> You: 1 | Word Master: 0
Play again? (y/n): y