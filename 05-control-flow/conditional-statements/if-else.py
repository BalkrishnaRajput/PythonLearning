
# --------------------------------------------------
                 If-Else Statement
# --------------------------------------------------
    
    An if-else statement is used to make decisions
    between two possible outcomes.

    The if block executes when the condition is True.

    The else block executes when the condition is False.

 Syntax:

    if condition:
        # Executes when condition is True
    else:
        # Executes when condition is False


# 1. Basic if-else statement

age = 16

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

# Output:
# You are not eligible to vote.


# 2. Checking positive or negative numbers

number = -5

if number >= 0:
    print("Positive number or zero.")
else:
    print("Negative number.")

# Output:
# Negative number.


# 3. Checking even or odd numbers

number = 7

if number % 2 == 0:
    print("Even number.")
else:
    print("Odd number.")

# Output:
# Odd number.


# 4. Checking pass or fail

marks = 45

if marks >= 50:
    print("Congratulations! You passed.")
else:
    print("Sorry! You failed.")

# Output:
# Sorry! You failed.


# 5. Checking login status

is_logged_in = False

if is_logged_in:
    print("Welcome back!")
else:
    print("Please log in first.")

# Output:
# Please log in first.


# 6. Checking password

password = "python123"

if password == "python123":
    print("Login successful.")
else:
    print("Incorrect password.")

# Output:
# Login successful.


# 7. Using logical operators

age = 20
has_id = False

if age >= 18 and has_id:
    print("Entry allowed.")
else:
    print("Entry denied.")

# Output:
# Entry denied.


# 8. Checking product availability

stock = 0

if stock > 0:
    print("Product is available.")
else:
    print("Product is out of stock.")

# Output:
# Product is out of stock.


# 9. Using user input

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("You entered an even number.")
else:
    print("You entered an odd number.")

# Example input: 10
# Output: You entered an even number.


# 10. Real-world example: ATM withdrawal

balance = 5000
withdrawal = 2000

if withdrawal <= balance:
    balance = balance - withdrawal
    print("Withdrawal successful.")
    print(f"Remaining balance: ₹{balance}")
else:
    print("Insufficient balance.")

# Output:
# Withdrawal successful.
# Remaining balance: ₹3000


    # --------------------------------------------------
    #                  Remember:
    # --------------------------------------------------

# if       = Checks the condition.
# True     = Executes the if block.
# else     = Executes when the if condition is False.
# :        = Starts a code block.
# Indent   = Identifies the statements inside a block.

* Important:
# Exactly one of the if or else blocks executes.
# An else statement does not have its own condition.
