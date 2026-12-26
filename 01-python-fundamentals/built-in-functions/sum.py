
# --------------------------------------------------
             sum() Function
# --------------------------------------------------
    The sum() function calculates the total of all
    numeric items in an iterable such as a list or tuple.

    It can also accept an optional starting value.

 Examples: sum([10, 20, 30]), sum((1, 2, 3))


# Real-world examples of sum()

    student_marks = [85, 90, 78, 95]
    shopping_prices = [100, 250, 150]
    expenses = (500, 300, 200)

    total_marks = sum(student_marks)
    total_shopping = sum(shopping_prices)
    total_expenses = sum(expenses)


# Display the values

    print(total_marks)                    # Output: 348
    print(total_shopping)                 # Output: 500
    print(total_expenses)                 # Output: 1000


# Using the optional start argument

    numbers = [10, 20, 30]
    result = sum(numbers, 100)

    print(result)                         # Output: 160


# Check the data type

print(type(total_marks))                  # Output: <class 'int'>
