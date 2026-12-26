# --------------------------------------------------
             Identity Operators
# --------------------------------------------------
    Used to check whether two variables refer
    to the same object in memory.

    Identity operators compare object identity,
    not just whether two values are equal.

 Examples: is, is not


# Real-world examples of identity operators

    list_one = [10, 20, 30]
    list_two = [10, 20, 30]
    list_three = list_one

    same_object = list_one is list_three
    different_object = list_one is not list_two
    same_values = list_one == list_two


# Display the values

    print(same_object)                # Output: True
    print(different_object)           # Output: True
    print(same_values)                # Output: True


# Check the data type

print(type(same_object))              # Output: <class 'bool'>