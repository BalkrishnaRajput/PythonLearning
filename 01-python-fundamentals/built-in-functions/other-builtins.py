
# --------------------------------------------------
             Other Built-in Functions
# --------------------------------------------------
    Python provides many built-in functions that
    help perform common operations without writing
    additional code.

 Examples: abs(), round(), sorted(), reversed(),
           enumerate(), zip(), any(), all()


# Real-world examples of built-in functions

    number = -25
    price = 99.567
    marks = [85, 70, 95, 80]
    names = ["John", "Alex", "Sarah"]

    positive_number = abs(number)         # Absolute value
    rounded_price = round(price, 2)       # Round decimal
    sorted_marks = sorted(marks)          # Sort values
    reversed_names = list(reversed(names)) # Reverse sequence


# Display the values

    print(positive_number)                # Output: 25
    print(rounded_price)                  # Output: 99.57
    print(sorted_marks)                   # Output: [70, 80, 85, 95]
    print(reversed_names)                 # Output: ['Sarah', 'Alex', 'John']


# Additional built-in functions

    print(abs(-10))                       # Output: 10
    print(round(3.14159, 2))              # Output: 3.14
    print(any([False, True, False]))      # Output: True
    print(all([True, True, True]))        # Output: True
    print(list(enumerate(names)))         # Output: [(0, 'John'), (1, 'Alex'), (2, 'Sarah')]


# Check the data type

print(type(positive_number))              # Output: <class 'int'>
print(type(sorted_marks))                 # Output: <class 'list'>
