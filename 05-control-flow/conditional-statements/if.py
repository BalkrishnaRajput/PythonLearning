
# --------------------------------------------------
                  If Statement
# --------------------------------------------------

    An if statement is used to make decisions
    based on a condition.

    The code inside the if block executes only
    when the condition is True.

    If the condition is False, Python skips
    the if block.

 Syntax:

    if condition:
        # Code to execute


# 1. Basic if statement

age = 20

if age >= 18:
    print("You are eligible to vote.")

# Output:
# You are eligible to vote.


# 2. If statement with a number

temperature = 35

if temperature > 30:
    print("It is a hot day.")

# Output:
# It is a hot day.


# 3. If statement with a string

name = "Rahul"

if name == "Rahul":
    print("Welcome Rahul!")

# Output:
# Welcome Rahul!


# 4. If statement with a boolean condition

is_logged_in = True

if is_logged_in:
    print("Welcome back!")

# Output:
# Welcome back!


# 5. If statement with a comparison

marks = 85

if marks >= 50:
    print("You passed the exam.")

# Output:
# You passed the exam.


# 6. If statement with a logical operator

age = 22
has_id = True

if age >= 18 and has_id:
    print("Entry allowed.")

# Output:
# Entry allowed.


# 7. If statement with membership operator

fruits = ["Apple", "Banana", "Mango"]

if "Mango" in fruits:
    print("Mango is available.")

# Output:
# Mango is available.


# 8. If statement with user input

age = int(input("Enter your age: "))

if age >= 18:
    print("You are an adult.")

# Example input: 20
# Output: You are an adult.


# 9. If statement with indentation

balance = 5000

if balance >= 1000:
    print("Sufficient balance.")
    print("You can make a purchase.")

# Output:
# Sufficient balance.
# You can make a purchase.


# --------------------------------------------------
# Remember:
# --------------------------------------------------

# if       = Checks a condition.
# True     = Executes the if block.
# False    = Skips the if block.
# :        = Starts the if block.
# Indent   = Identifies the code inside the block.
#
# Important:
# Python uses indentation (usually 4 spaces)
# to identify which statements belong to the if block.
