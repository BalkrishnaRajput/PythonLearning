# --------------------------------------------------
             Logical Operators
# --------------------------------------------------
    Used to combine multiple conditions or
    reverse a Boolean condition.

    Logical operators return results based on
    the truth values of the given expressions.

 Examples: and, or, not


# Real-world examples of logical operators

    age = 22
    has_id = True
    has_ticket = False

    can_enter = age >= 18 and has_id
    can_watch = has_ticket or has_id
    is_minor = not (age >= 18)


# Display the values

    print(can_enter)                    # Output: True
    print(can_watch)                    # Output: True
    print(is_minor)                     # Output: False


# Check the data type

print(type(can_enter))                  # Output: <class 'bool'>