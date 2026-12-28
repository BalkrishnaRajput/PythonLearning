# --------------------------------------------------
                Escape Characters
# --------------------------------------------------

    Escape characters are special sequences used
    inside strings to represent special characters
    or control how text is displayed.

    They begin with a backslash (\).

 Examples: \n, \t, \", \', \\


# 1. New line (\n)

message = "Hello\nPython"

print(message)

# Output:
# Hello
# Python


# 2. Tab space (\t)

message = "Name:\tRahul"

print(message)                      # Output: Name:    Rahul


# 3. Double quotation mark (\")

message = "He said, \"Python is easy!\""

print(message)
# Output: He said, "Python is easy!"


# 4. Single quotation mark (\')

message = 'It\'s a beautiful day.'

print(message)                      # Output: It's a beautiful day.


# 5. Backslash (\\)

path = "C:\\Users\\Rahul\\Documents"

print(path)
# Output: C:\Users\Rahul\Documents


# 6. Carriage return (\r)

message = "Hello\rPython"

print(message)                      # Output: Python


# 7. Backspace (\b)

message = "Hello\b!"

print(message)                      # Output: Hell!


# 8. Unicode character (\u)

heart = "\u2764"

print(heart)                        # Output: ❤


# 9. Raw strings (r)

# Raw strings treat backslashes as ordinary characters
# for most escape-sequence purposes.

path = r"C:\Users\Rahul\Documents"

print(path)
# Output: C:\Users\Rahul\Documents


# Real-world example: formatted contact information

name = "Rahul"
phone = "9876543210"
email = "rahul@gmail.com"

contact = f"Name:\t{name}\nPhone:\t{phone}\nEmail:\t{email}"

print(contact)

# Output:
# Name:   Rahul
# Phone:  9876543210
# Email:  rahul@gmail.com


    # --------------------------------------------------
    # Remember:
    # --------------------------------------------------

# \n  = New line.
# \t  = Tab space.
# \"  = Double quotation mark.
# \'  = Single quotation mark.
# \\  = Backslash.
# \r  = Carriage return.
# \b  = Backspace.
# \u  = Unicode character escape.
# r   = Raw string prefix.