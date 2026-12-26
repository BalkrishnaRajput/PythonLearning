
# --------------------------------------------------
             print() Function
# --------------------------------------------------
    The print() function is used to display information
    such as text, numbers, variables, and expressions
    on the screen.

    It supports multiple arguments and useful
    parameters such as sep and end.

 Examples: print("Hello"), print(10), print("Age:", 25)


# Real-world examples of print()

    name = "Alex"
    age = 25
    city = "Bengaluru"


# Display the values

    print(name)                           # Output: Alex
    print(age)                            # Output: 25
    print(city)                           # Output: Bengaluru


# Printing multiple values

    print("Name:", name)                  # Output: Name: Alex
    print("Age:", age)                    # Output: Age: 25


# Using sep parameter

    print("Python", "Java", "JavaScript", sep=" | ")
    # Output: Python | Java | JavaScript


# Using end parameter

    print("Hello", end=" ")
    print("World")
    # Output: Hello World


# Printing formatted values

    print(f"My name is {name} and I am {age} years old.")
    # Output: My name is Alex and I am 25 years old.


# Check the data type

print(type(name))                         # Output: <class 'str'>
