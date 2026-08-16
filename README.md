---

## Files explained

### `expense.py`

This is the main program file containing all the logic. It includes:

- **`Expense` class** — the blueprint for a single expense object.
  Stores id, amount, category, description and date. Raises a
  ValueError if a negative amount is provided.

- **`main()`** — the entry point. Loads saved expenses then runs
  the main menu loop until the user exits.

- **`show_menu()`** — displays the numbered menu options.

- **`get_choice()`** — gets the user's menu selection.

- **`handle_choice()`** — directs the user to the right function
  based on their menu selection.

- **`add_expense()`** — collects expense details from the user,
  validates the amount, creates an Expense object, adds it to the
  list and saves to file.

- **`view_expenses()`** — displays all expenses in a formatted
  table with a running total at the bottom.

- **`search_expenses()`** — lets the user filter expenses by
  category, date or description keyword and displays matching
  results with a subtotal.

- **`view_summary()`** — calculates and displays total spending,
  average expense, spending by category and the highest spending
  category.

- **`delete_expense()`** — shows the expense list, asks for an ID,
  confirms with the user and removes the expense. Renumbers
  remaining expenses after deletion.

- **`save_expenses()`** — converts all Expense objects to
  dictionaries and writes them to expenses.json.

- **`load_expenses()`** — reads expenses.json on startup and
  converts each dictionary back into an Expense object.

- **`calculate_total()`** — helper function that takes a list of
  expenses and returns the total amount. Used by tests.

- **`calculate_category_totals()`** — helper function that takes
  a list of expenses and returns a dictionary of category totals.
  Used by tests.

- **`filter_by_category()`** — helper function that takes a list
  of expenses and a category name and returns matching expenses.
  Used by tests.

### `test_expense.py`

Contains 13 pytest tests that verify the core logic of the program:

- Tests for the Expense class (correct creation, negative amount
  rejection)
- Tests for calculate_total (correct sum, empty list, single item)
- Tests for calculate_category_totals (correct grouping, empty
  list, single category)
- Tests for filter_by_category (found, not found, case
  insensitive, empty list)

### `expenses.json`

Automatically created when you add your first expense. Stores all
expense data in JSON format so it persists between sessions. You
do not need to create or edit this file manually.

---

## Design decisions

**Why JSON for storage?**

JSON was chosen because it is simple, human-readable, and requires
no external database setup. The file can be opened and read in any
text editor, which makes debugging easy. For a personal expense
tracker used by one person, JSON is more than sufficient.

**Why a command-line interface?**

Keeping the program terminal-based allowed the focus to stay on
Python fundamentals — functions, classes, file handling, loops,
and data structures — rather than on building a graphical interface.
It also keeps the program lightweight and easy to run on any machine.

**Why does the Expense class only validate negative amounts?**

The check for zero or negative amounts happens at the input stage
in add_expense() using a while loop, giving the user multiple
chances to correct their input. The class itself only blocks
genuinely invalid negative numbers as a safety net. This separation
keeps the class clean while still protecting data integrity.

**Why renumber IDs after deletion?**

When an expense is deleted, the remaining expenses are renumbered
so IDs are always consecutive starting from 1. This makes the
delete feature more user-friendly since the user always sees a
clean numbered list with no gaps.

---

## What I learned building this

- How to structure a Python program using functions and classes
- How to read and write JSON files for persistent data storage
- How to validate user input and handle exceptions gracefully
- How to write pytest tests for functions that manipulate data
- How to think about separating concerns — keeping data logic
  separate from display logic and input handling
- How to build a project incrementally, one stage at a time
