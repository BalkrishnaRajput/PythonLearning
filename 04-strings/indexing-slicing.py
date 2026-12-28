# --------------------------------------------------
             String Indexing and Slicing
# --------------------------------------------------
    Indexing is used to access a single character
    from a string.

    Slicing is used to extract a portion of a string.

    Positive indexing starts from 0.
    Negative indexing starts from -1.

 Examples: text[0], text[-1], text[0:3]


# Our sample string

text = "PYTHON"

# Character positions:
#
# Positive:  P   Y   T   H   O   N
#            0   1   2   3   4   5
#
# Negative: -6  -5  -4  -3  -2  -1


# Positive indexing

print(text[0])                      # Output: P
print(text[1])                      # Output: Y
print(text[2])                      # Output: T


# Negative indexing

print(text[-1])                     # Output: N
print(text[-2])                     # Output: O
print(text[-3])                     # Output: H


# Slicing

# Syntax: string[start:stop]

print(text[0:3])                    # Output: PYT
print(text[2:5])                    # Output: THO
print(text[1:4])                    # Output: YTH


# Slicing from the beginning

print(text[:3])                     # Output: PYT


# Slicing until the end

print(text[3:])                     # Output: HON


# Copy the entire string using slicing

print(text[:])                      # Output: PYTHON


# Negative indexing with slicing

print(text[-3:])                    # Output: HON
print(text[:-2])                    # Output: PYTH


# Slicing with a step

# Syntax: string[start:stop:step]

print(text[::1])                    # Output: PYTHON
print(text[::2])                    # Output: PTO
print(text[1::2])                   # Output: YHN


# Reverse a string

print(text[::-1])                   # Output: NOHTYP


# Real-world examples

website = "www.google.com"

print(website[4:10])                # Output: google

username = "developer"

print(username[0])                  # Output: d
print(username[-1])                 # Output: r
print(username[:3])                 # Output: dev


# --------------------------------------------------
# Remember:
# --------------------------------------------------

# Indexing  = Pick one character.
# Slicing   = Pick a group of characters.
# Start is included, but stop is excluded.
# Step tells Python how many positions to jump.
# [::-1] reverses the string.