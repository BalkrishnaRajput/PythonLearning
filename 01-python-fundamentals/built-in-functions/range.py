
# --------------------------------------------------
             range() Function
# --------------------------------------------------
    The range() function generates a sequence of
    integers, commonly used in loops.

    It supports three arguments:
    start, stop, and step.

    The stop value is excluded from the sequence.

 Examples: range(5), range(1, 6), range(2, 10, 2)


# Real-world examples of range()

    numbers = range(1, 6)                 # Numbers from 1 to 5
    even_numbers = range(2, 11, 2)        # Even numbers from 2 to 10
    countdown = range(5, 0, -1)          # Countdown from 5 to 1


# Display the values

    print(list(numbers))                  # Output: [1, 2, 3, 4, 5]
    print(list(even_numbers))             # Output: [2, 4, 6, 8, 10]
    print(list(countdown))                # Output: [5, 4, 3, 2, 1]


# Check the data type

    print(type(numbers))                      # Output: <class 'range'>
