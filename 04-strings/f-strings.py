# --------------------------------------------------
                    F-Strings
# --------------------------------------------------

    F-strings are used to insert variables and
    expressions directly inside a string.

    An f-string starts with the letter f before
    the opening quotation mark.

    Values are placed inside curly brackets {}.

 Examples: f"Hello {name}", f"{price:.2f}"


# 1. Basic f-string

name = "Rahul"

message = f"Hello, {name}!"

print(message)                      # Output: Hello, Rahul!


# 2. Using multiple variables

name = "Alex"
age = 25
country = "India"

message = f"My name is {name}, I am {age} years old, and I live in {country}."

print(message)
# Output: My name is Alex, I am 25 years old, and I live in India.


# 3. Performing calculations inside f-strings

a = 10
b = 20

print(f"Total: {a + b}")            # Output: Total: 30
print(f"Difference: {b - a}")       # Output: Difference: 10
print(f"Multiplication: {a * b}")   # Output: Multiplication: 200


# 4. Formatting decimal numbers

price = 99.999

print(f"Price: ₹{price:.2f}")       # Output: Price: ₹100.00


# 5. Formatting percentages

score = 0.85

print(f"Score: {score:.0%}")        # Output: Score: 85%


# 6. Adding commas to large numbers

salary = 250000

print(f"Salary: ₹{salary:,}")       # Output: Salary: ₹250,000


# 7. Calling methods inside f-strings

name = "rahul kumar"

print(f"Name: {name.title()}")
# Output: Name: Rahul Kumar


# 8. Using expressions inside f-strings

marks = 85

print(f"Marks: {marks}")
print(f"Next target: {marks + 10}")
# Output:
# Marks: 85
# Next target: 95


# 9. Real-world example: student information

student_name = "Rahul"
subject = "Python"
marks = 92
total_marks = 100

percentage = (marks / total_marks) * 100

print(f"Student: {student_name}")
print(f"Subject: {subject}")
print(f"Marks: {marks}/{total_marks}")
print(f"Percentage: {percentage:.1f}%")

# Output:
# Student: Rahul
# Subject: Python
# Marks: 92/100
# Percentage: 92.0%


    # --------------------------------------------------
    # Remember:
    # --------------------------------------------------

# f before a string = Enables f-string formatting.
# {}                = Holds a variable or expression.
# {:.2f}            = Shows 2 decimal places.
# {:.1%}            = Shows percentage with 1 decimal.
#
# f-strings are usually the easiest choice
# for inserting values into strings.