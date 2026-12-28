# --------------------------------------------------
                 String Methods
# --------------------------------------------------
    String methods are built-in functions used
    to work with and manipulate strings.

    They help us change letter cases, remove spaces,
    replace text, search, and check string content.

 Examples: upper(), lower(), strip(), replace()


# Sample string

text = "  Hello Python World  "


# Change letter cases

print(text.upper())                 # Output:   HELLO PYTHON WORLD
print(text.lower())                 # Output:   hello python world
print(text.title())                 # Output:   Hello Python World
print(text.capitalize())            # Output:   hello python world
print(text.swapcase())              # Output:   hELLO pYTHON wORLD


# Remove unnecessary spaces

print(text.strip())                 # Output: Hello Python World
print(text.lstrip())                # Output: Hello Python World  
print(text.rstrip())                # Output:   Hello Python World


# Replace text

message = "I love Java"

print(message.replace("Java", "Python"))
# Output: I love Python


# Find text

language = "I am learning Python"

print(language.find("Python"))      # Output: 13
print(language.find("Java"))        # Output: -1


# Count occurrences

sentence = "Python is easy. Python is powerful."

print(sentence.count("Python"))     # Output: 2


# Check the beginning and ending

website = "www.google.com"

print(website.startswith("www"))    # Output: True
print(website.endswith(".com"))     # Output: True


# Check string content

print("Python".isalpha())           # Output: True
print("12345".isdigit())            # Output: True
print("Python123".isalnum())        # Output: True
print("hello".islower())            # Output: True
print("HELLO".isupper())            # Output: True
print("   ".isspace())              # Output: True


# Split a string into a list

names = "Rahul,Alex,John"

print(names.split(","))
# Output: ['Rahul', 'Alex', 'John']


# Join list items into a string

languages = ["Python", "Java", "JavaScript"]

print(", ".join(languages))
# Output: Python, Java, JavaScript


# Real-world example: cleaning user input

user_name = "   rahul kumar   "

clean_name = user_name.strip().title()

print(clean_name)                   # Output: Rahul Kumar


    # --------------------------------------------------
    # Remember:
    # --------------------------------------------------

# upper()       = Make everything uppercase.
# lower()       = Make everything lowercase.
# strip()       = Remove spaces from both ends.
# replace()     = Replace one piece of text.
# find()        = Find the position of text.
# count()       = Count how many times text appears.
# split()       = String into a list.
# join()        = List items into a string.

''' Important: String methods return new strings.
    The original string is not changed automatically. '''