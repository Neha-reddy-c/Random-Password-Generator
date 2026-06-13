# Random Password Generator 🔑

A lightweight, interactive Python command-line utility that builds secure, randomized passwords. It gives you full control over the password's exact composition by letting you specify the total length and individual counts for letters, numerical digits, and special characters.

## 📋 Table of Contents
- [Features](#features)
- [How It Works](#how-it-works)
- [Validation Rules](#validation-rules)
- [Prerequisites](#prerequisites)
- [How to Run](#how-it-works)

---

## ✨ Features
- **Customized Composition:** Choose exactly how many alphabetic characters, digits, and symbols make up your password.
- **Dynamic Tracking:** Displays the remaining available character budget in real-time as you configure your preferences.
- **Enhanced Security:** Converts the final pool of chosen characters into a list and utilizes a true shuffle algorithm (`random.shuffle`) so patterns cannot be easily guessed.

---

## 🕹️ How It Works

1. Run the script and input your desired **total length** (must be between 8 and 16 characters).
2. Enter the amount of **letters** you want to include.
3. The application calculates the remaining allocation space and prompts you for the number of **digits**.
4. Allocate your final remaining slots to **special characters** (`!`, `@`, `$`, `&`, `*`, `-`).
5. The script generates, scrambles, and prints out your secure password string!

---

## ⚠️ Validation Rules
To prevent buffer overflows and formatting errors, the program features built-in safety checks:
* **Length Guard:** Passwords must strictly be between 8 and 16 characters total.
* **Space Enforcement:** If you attempt to request more numbers or symbols than your remaining unallocated slot pool allows, the execution will abort safely with an error message.

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Neha-reddy-c/Random-Password-Generator.git](https://github.com/Neha-reddy-c/Random-Password-Generator.git)

2. **Navigate to the project directory:**
   ```bash
   cd Random-Password-Generator

3. **Run the program:**
   ```bash
   python "Random Passowrd Generator.py"
