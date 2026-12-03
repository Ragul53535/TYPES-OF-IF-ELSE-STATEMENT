
# Python Conditional Statements

## 📌 Project Description

This project demonstrates different types of conditional statements in Python.

It contains three programs that use conditions to make decisions based on user input.

The programs cover:
- Ladder If-Else
- Nested If-Else
- Match-Case

## 🛠️ Technologies Used

- Python 3.10 or above
- Visual Studio Code

## 📂 Project Structure

```text
CONDITIONAL STATEMENTS/
│
└── CONDITION.PY
```

## 📖 Programs Explained

### 1. Ladder If-Else

This program evaluates a player's score and displays their performance level.

The user enters their score, and the program checks the score using multiple conditions.

| Score Range | Result |
|---|---|
| 90–100 | Great player |
| 80–89 | Good player |
| 70–80 | Average player |
| 60–70 | Below the average player |
| 50–60 | Poor player |
| Below 50 or above 100 | Not qualified for next match squad |

**Concepts Used:**
- `if`, `elif`, and `else`
- Integer input using `int()`
- Logical operators using `and`

### 2. Nested If-Else

This program demonstrates nested conditional statements using a prize input.

The user enters a prize, and the program checks whether the prize is gold.

- If the prize is `gold`, the program displays the winner message.
- The inner condition checks whether the prize is `silver`.
- If the prize is not gold, the program displays a message indicating that the user is not qualified for the next match.

**Concepts Used:**
- Nested `if` statements
- String input using `input()`
- String comparison
- Conditional decision-making

### 3. Match-Case

This program checks the entered cost and displays the corresponding payment amount.

The user enters a cost, and the program matches it against predefined values.

| Cost | Output |
|---|---|
| 100.2 | You have to pay 100.2 |
| 200.5 | You have to pay 200.5 |
| 300.7 | You have to pay 300.7 |
| 400.9 | You have to pay 400.9 |
| 500.1 | You have to pay 500.1 |
| Any other cost | Incorrect cost message |

**Concepts Used:**
- `match` and `case`
- Float input using `float()`
- Wildcard case using `case _`
- Pattern matching

## ▶️ How to Run

1. Install Python 3.10 or above.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

```bash
python CONDITION.PY
```

5. Enter the required input when prompted.

## 🎯 Learning Objectives

- Understand Python conditional statements.
- Learn the difference between `if`, `elif`, and `else`.
- Understand nested conditional statements.
- Learn how to use `match-case` statements.
- Practice taking input from users.
- Apply conditions to real-world examples.

## 👨‍💻 Author

Ragul
