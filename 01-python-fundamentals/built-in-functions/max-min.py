
# --------------------------------------------------
             max() and min() Functions
# --------------------------------------------------
    The max() function returns the largest value
    from a collection or a group of values.

    The min() function returns the smallest value
    from a collection or a group of values.

 Examples: max([10, 20, 30]), min([10, 20, 30])


# Real-world examples of max() and min()

    student_marks = [85, 90, 78, 95, 88]
    product_prices = [100, 250, 150, 50]
    temperatures = [-2, 5, 12, 8]

    highest_marks = max(student_marks)
    lowest_marks = min(student_marks)

    expensive_product = max(product_prices)
    cheapest_product = min(product_prices)

    highest_temperature = max(temperatures)
    lowest_temperature = min(temperatures)


# Display the values

    print(highest_marks)                  # Output: 95
    print(lowest_marks)                   # Output: 78
    print(expensive_product)              # Output: 250
    print(cheapest_product)               # Output: 50
    print(highest_temperature)            # Output: 12
    print(lowest_temperature)             # Output: -2


# Check the data type

print(type(highest_marks))                # Output: <class 'int'>
