
# --------------------------------------------------
             input() Function
# --------------------------------------------------
    The input() function is used to receive information
    from the user through the keyboard.

    By default, input() always returns the entered
    information as a string (str).

 Examples: input(), input("Enter your name: ")


# Real-world examples of input()

    name = input("Enter your name: ")
    age = input("Enter your age: ")
    city = input("Enter your city: ")


# Display the values

    print(name)
    print(age)
    print(city)


# Check the data type

print(type(name))                         # Output: <class 'str'>
print(type(age))                          # Output: <class 'str'>
print(type(city))                         # Output: <class 'str'>


# Converting user input into another data type

    user_age = int(input("Enter your age: "))
    product_price = float(input("Enter product price: "))

    print(user_age)
    print(product_price)

    print(type(user_age))                 # Output: <class 'int'>
    print(type(product_price))            # Output: <class 'float'>
