# --------------------------------------------------
             Membership Operators
# --------------------------------------------------
    Used to check whether a particular value
    exists inside a collection or sequence.

    Membership operators return Boolean values
    (True or False).

 Examples: in, not in


# Real-world examples of membership operators

    fruits = ["apple", "banana", "orange"]
    available_numbers = [10, 20, 30, 40]

    has_apple = "apple" in fruits
    has_mango = "mango" in fruits
    has_grapes = "grapes" not in fruits
    has_number = 50 not in available_numbers


# Display the values

    print(has_apple)                  # Output: True
    print(has_mango)                  # Output: False
    print(has_grapes)                 # Output: True
    print(has_number)                 # Output: True


# Check the data type

print(type(has_apple))                # Output: <class 'bool'>