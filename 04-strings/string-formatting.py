# --------------------------------------------------
                String Formatting
# --------------------------------------------------
    String formatting is used to insert values
    into a string.

    It helps create dynamic and readable messages.

    Python provides different ways to format strings.

 Examples: format(), {}, {:.2f}


# 1. Using placeholders {}

name = "Rahul"

message = "Hello, {}!".format(name)

print(message)                      # Output: Hello, Rahul!


# 2. Using multiple placeholders

name = "Alex"
age = 25
country = "India"

message = "My name is {}, I am {} years old, and I live in {}.".format(
    name, age, country
)

print(message)
# Output: My name is Alex, I am 25 years old, and I live in India.


# 3. Using positional indexes

message = "I like {0} and {1}.".format("Python", "Java")

print(message)                      # Output: I like Python and Java.


# 4. Reusing positional indexes

message = "{0} is easy. I love {0}.".format("Python")

print(message)                      # Output: Python is easy. I love Python.


# 5. Using named placeholders

message = "Hello {name}, welcome to {course}.".format(
    name="Rahul",
    course="Python"
)

print(message)
# Output: Hello Rahul, welcome to Python.


# 6. Formatting decimal numbers

price = 99.999

print("Price: {:.2f}".format(price))
# Output: Price: 100.00


# 7. Controlling decimal places

number = 3.14159

print("{:.2f}".format(number))      # Output: 3.14
print("{:.3f}".format(number))      # Output: 3.142


# 8. Adding commas to large numbers

salary = 250000

print("{:,}".format(salary))        # Output: 250,000


# 9. Adding percentage formatting

score = 0.85

print("{:.0%}".format(score))       # Output: 85%


# Real-world example: creating a product bill

product = "Keyboard"
quantity = 2
price = 750.50

total = quantity * price

bill = """
Product: {}
Quantity: {}
Price: ₹{:.2f}
Total: ₹{:.2f}
""".format(product, quantity, price, total)

print(bill)


    # --------------------------------------------------
    # Remember:
    # --------------------------------------------------

# {}       = Placeholder for a value.
# format() = Inserts values into placeholders.
# {0}      = Use the value at position 0.
# {:.2f}   = Display 2 digits after the decimal.
# {:,}     = Add commas to large numbers.
# {:.0%}   = Display a percentage with no decimals.