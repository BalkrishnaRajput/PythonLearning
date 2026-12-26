
# --------------------------------------------------
             Type Casting in Python
# --------------------------------------------------
    Type casting is the process of converting a value
    from one data type into another data type.

    Python provides built-in functions such as int(),
    float(), str(), bool(), list(), tuple(), set() and dict().

 Examples: int("10"), float(10), str(100), bool(1)


# Real-world examples of type casting

    age = "25"
    price = 99
    quantity = "3"

    converted_age = int(age)             # String to Integer
    converted_price = float(price)       # Integer to Float
    converted_quantity = int(quantity)   # String to Integer

    product_name = "Laptop"
    converted_name = str(product_name)   # String conversion


# Display the values

    print(converted_age)                 # Output: 25
    print(converted_price)               # Output: 99.0
    print(converted_quantity)            # Output: 3
    print(converted_name)                # Output: Laptop


# Check the data types

print(type(converted_age))               # Output: <class 'int'>
print(type(converted_price))             # Output: <class 'float'>
print(type(converted_name))               # Output: <class 'str'>


# Additional type casting examples

    number = 10
    decimal = 5.5
    text = "Python"

    print(float(number))                 # Output: 10.0
    print(int(decimal))                  # Output: 5
    print(str(number))                   # Output: 10
    print(bool(number))                  # Output: True
    print(list(text))                    # Output: ['P', 'y', 't', 'h', 'o', 'n']
    print(tuple(text))                   # Output: ('P', 'y', 't', 'h', 'o', 'n')
    print(set(text))                     # Output: Set of unique characters
