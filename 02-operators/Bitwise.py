# --------------------------------------------------
             Bitwise Operators
# --------------------------------------------------
    Used to perform operations on individual bits
    of integer values.

    These operators work on the binary representation
    of numbers.

 Examples: &, |, ^, ~, <<, >>


# Real-world examples of bitwise operators

    x = 5
    y = 3

    bitwise_and = x & y                # AND
    bitwise_or = x | y                 # OR
    bitwise_xor = x ^ y                # XOR
    bitwise_not = ~x                   # NOT
    left_shift = x << 1                # Left Shift
    right_shift = x >> 1               # Right Shift


# Display the values

    print(bitwise_and)                 # Output: 1
    print(bitwise_or)                  # Output: 7
    print(bitwise_xor)                 # Output: 6
    print(bitwise_not)                 # Output: -6
    print(left_shift)                  # Output: 10
    print(right_shift)                 # Output: 2


# Check the data type

print(type(bitwise_and))               # Output: <class 'int'>