# 🎮 Hangman Game (Python)

A command-line Hangman game built using Python.
This project was inspired by a **Codédex tutorial**, but extended with additional features such as a visual hangman, difficulty levels, and randomized themes.

## 🔍 Features

* 🎯 **Multiple difficulty levels** (Easy, Medium, Difficult)
* 🎲 **Randomized themes** (Countries or Animals)
* 🪓 **ASCII Hangman visualization** that updates with wrong guesses
* 🔤 **Dynamic word guessing system** using loops and conditions
* 🧠 Increasing word complexity based on difficulty

## ⚙️ How It Works

* A random theme and word are selected using Python’s `random` module
* The player guesses letters one by one
* Correct guesses reveal letters in the word
* Incorrect guesses reduce attempts and progress the hangman drawing
* The game ends when:

  * ✅ The player guesses the word, or
  * ❌ All attempts are used

## 🛠️ Concepts Used

* Python basics (variables, lists, strings)
* `random` module for word and theme selection
* `while` loops for game flow
* `for` loops for letter matching
* `if` conditions for game logic

## ▶️ How to Run

1. Make sure Python is installed
2. Run the script:

   ```bash
   python main.py
   ```
3. Choose a difficulty and start guessing!

## 📌 Example Output

```
Current word: c a _ a _ a
Guess a letter: n
Great Guess!
```

## 📚 Inspiration

* Based on a Codédex tutorial, with added features and enhancements

---

💡 This project demonstrates core Python programming concepts through an interactive game.
