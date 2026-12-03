# Week 2: Control Flow

This week your programs learn to decide and repeat: `if/elif/else`, `for` and `while` loops, `range()`, `enumerate()`, `break` and `continue`.

## Your tasks

### Part A — functions in `exercises.py`

Open `exercises.py` and complete each function. The docstrings explain each task and show examples.

1. **Grade calculator** — `grade_letter(score)` turns a score from 0 to 100 into a letter grade: 90+ is `"A"`, 80+ is `"B"`, 70+ is `"C"`, 60+ is `"D"`, anything lower is `"F"`. A score outside 0–100 raises `ValueError`.
2. **Guessing-game helper** — `check_guess(secret, guess)` returns `"too low"`, `"too high"`, or `"correct"`. The game below uses it.
3. **FizzBuzz** — `fizzbuzz(n)` returns a list of strings for the numbers 1 to n: `"FizzBuzz"` for multiples of 15, `"Fizz"` for multiples of 3, `"Buzz"` for multiples of 5, and the number itself as a string otherwise.
4. **Multiplication tables** — `multiplication_table(n, upto=10)` returns the list of products `n×1, n×2, …` up to `upto`.

### Part B — two small programs (new files)

5. **Number guessing game** — create `guessing_game.py`. The computer picks a secret number from 1 to 100. The player has **7 attempts**: after each guess, print whether it is too low or too high (use your `check_guess` function — import it from `exercises`). **Validate the input**: if the player types something that is not a number, or a number outside 1–100, print a friendly message and do not use up an attempt. Print a win message with the number of attempts used, or a "game over" message that reveals the secret.
   *This game is this week's deliverable.*
6. **Simple ATM menu loop** — create `atm.py`. Start with a balance of 1000. Loop showing a menu: `1` check balance, `2` deposit, `3` withdraw, `4` quit. Withdrawals cannot exceed the balance (print a message instead). The loop ends only when the user chooses quit — that is your `while` loop with a `break`.

## Run the self-check tests

From this folder, in your VS Code terminal:

```
python -m pytest
```

The tests cover the Part A functions. The two programs in Part B you test yourself by playing them — try to break your guessing game with bad input!

## Submitting

When all the tests pass and both programs run, **push your work to your own copy of this repository** (the one you created with "Use this template"), then paste your repo link as your submission in Google Classroom.
