# --------------------------------------------------
                 String Operations
# --------------------------------------------------

    String operations are used to combine,
    repeat, compare, and check strings.

    Python supports different operators
    for working with strings.

 Examples: +, *, in, not in, ==, !=


# 1. String concatenation (+)

# Joins two or more strings together.

first_name = "Rahul"
last_name = "Kumar"

full_name = first_name + " " + last_name

print(full_name)                    # Output: Rahul Kumar


# 2. String repetition (*)

# Repeats a string multiple times.

text = "Python "

print(text * 3)                     # Output: Python Python Python


# 3. Membership operator (in)

# Checks whether a character or word exists in a string.

message = "I am learning Python"

print("Python" in message)          # Output: True
print("Java" in message)            # Output: False


# 4. Not in operator

# Checks whether a character or word does not exist.

message = "I am learning Python"

print("Java" not in message)        # Output: True
print("Python" not in message)      # Output: False


# 5. Equality operator (==)

# Checks whether two strings contain the same text.

name1 = "Rahul"
name2 = "Rahul"

print(name1 == name2)               # Output: True


# 6. Not equal operator (!=)

name1 = "Rahul"
name2 = "Alex"

print(name1 != name2)               # Output: True


# 7. Comparing strings

# String comparison is case-sensitive.

print("Python" == "Python")         # Output: True
print("Python" == "python")         # Output: False


# 8. String length using len()

text = "Python"

print(len(text))                    # Output: 6


# 9. Combining string operations

first_name = "rahul"
last_name = "kumar"

full_name = first_name.title() + " " + last_name.title()

print(full_name)                    # Output: Rahul Kumar


# 10. Strings are immutable

# Strings cannot be changed directly using indexing.

language = "Python"

# language[0] = "J"                 # Error: strings cannot be modified

# Create a new string instead.

language = "J" + language[1:]

print(language)                     # Output: Jython


    # --------------------------------------------------
    # Remember:
    # --------------------------------------------------

# +       = Join strings.
# *       = Repeat strings.
# in      = Check whether text exists.
# not in  = Check whether text does not exist.
# ==      = Check whether strings are equal.
# !=      = Check whether strings are different.
# len()   = Count the characters.

''' Important: Strings are immutable.
*   You can create a new string, but cannot directly change an existing string. '''