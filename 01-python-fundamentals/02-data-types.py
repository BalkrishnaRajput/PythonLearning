'''
# Datatype : In Python, there are eight primary built-in data types, 
             divided into four primitive types (int, float, str, and bool) for single values 
             & four non-primitive types (list, tuple, set, and dict) for collections of data. 


--------------------------------------------------
                    int (Integer)
--------------------------------------------------
    Represents whole numbers without decimal points.
    Integers can be positive, negative, or zero.

 Examples: 10, -5, 0, 100 '''


# Real-world examples of integers:

    age = 22                 # A person's age
    temperature = -5         # Temperature in Celsius
    total_students = 30      # Number of students
    bank_balance = 5000      # Balance in whole currency units


# Display the values

    print(age)               # Output: 22
    print(temperature)       # Output: -5
    print(total_students)    # Output: 30
    print(bank_balance)      # Output: 5000


# Check the data type

    print(type(age))         # Output: <class 'int'>


'''--------------------------------------------------
             float (Floating-Point)
   --------------------------------------------------
    Represents numbers that contain decimal points.
    Floats can be positive, negative, or zero.
    
 Examples: 3.14, -0.5, 10.0, 0.0 '''


# Real-world examples of floats

    pi = 3.14159                 # Mathematical value of Pi
    temperature = -0.5           # Temperature in Celsius
    product_price = 99.99        # Price of a product
    height = 5.9                 # Height in feet
    average_score = 87.5         # Average exam score


# Display the values

    print(pi)                    # Output: 3.14159
    print(temperature)           # Output: -0.5
    print(product_price)         # Output: 99.99
    print(height)                # Output: 5.9
    print(average_score)         # Output: 87.5


# Check the data type

print(type(pi))              # Output: <class 'float'>


'''--------------------------------------------------
             str (String)
   --------------------------------------------------
    Represents text or alphanumeric characters.
    Strings are enclosed in single (' ') or double (" ") quotes.

 Examples: 'Hello', "Python123", 'Hello World', '''


# Real-world examples of strings

    name = "Alex"                       # A person's name
    greeting = "Hello, World!"          # A greeting message
    email = "alex@example.com"          # An email address
    phone_number = "9876543210"         # A phone number
    country = "India"                   # A country name


# Display the values

    print(name)                         # Output: Alex
    print(greeting)                     # Output: Hello, World!
    print(email)                        # Output: alex@example.com
    print(phone_number)                 # Output: 9876543210
    print(country)                      # Output: India


# Check the data type

print(type(name))                       # Output: <class 'str'>


'''--------------------------------------------------
             bool (Boolean)
   --------------------------------------------------
    Represents logical values that can be either True or False.
    Boolean values are commonly used in conditions and decision-making.

 Examples: True, False '''


# Real-world examples of booleans

    is_logged_in = True                 # User login status
    is_adult = True                     # Age verification status
    is_raining = False                  # Weather condition
    has_permission = True               # Access permission
    is_available = False                # Product availability


# Display the values

    print(is_logged_in)                 # Output: True
    print(is_adult)                     # Output: True
    print(is_raining)                   # Output: False
    print(has_permission)               # Output: True
    print(is_available)                 # Output: False


# Check the data type

print(type(is_logged_in))               # Output: <class 'bool'>



''' --------------------------------------------------
             list (List)
    --------------------------------------------------
    Represents an ordered, changeable (mutable) collection of items.
    Lists are enclosed in square brackets [ ].
    Lists allow duplicate values and can store different data types.

 Examples: [1, 2, 3], ["apple", "banana"], [1, "apple", 3.5] '''


# Real-world examples of lists

    fruits = ["apple", "banana", "orange"]       # A list of fruits
    student_marks = [85, 90, 78, 95]             # Student marks
    shopping_list = ["milk", "bread", "eggs"]    # Shopping items
    mixed_data = [25, "Python", 3.14, True]      # Different data types


# Display the values

    print(fruits)                                # Output: ['apple', 'banana', 'orange']
    print(student_marks)                         # Output: [85, 90, 78, 95]
    print(shopping_list)                         # Output: ['milk', 'bread', 'eggs']
    print(mixed_data)                            # Output: [25, 'Python', 3.14, True]


# Check the data type

    print(type(fruits))                              # Output: <class 'list'>


''' --------------------------------------------------
             tuple (Tuple)
    --------------------------------------------------
    Represents an ordered, unchangeable (immutable) collection of items.
    Tuples are enclosed in parentheses ( ).
    Tuples allow duplicate values and can store different data types.

 Examples: (10, 20, 30), ("apple", "banana"), (1, "x", 3.5) '''


# Real-world examples of tuples

    coordinates = (12.9716, 77.5946)             # Geographic coordinates
    rgb_color = (255, 100, 50)                   # RGB color values
    birth_date = (15, 8, 2000)                   # Day, month, and year
    student_info = ("Alex", 22, "Python")        # Student information


# Display the values

    print(coordinates)                           # Output: (12.9716, 77.5946)
    print(rgb_color)                              # Output: (255, 100, 50)
    print(birth_date)                             # Output: (15, 8, 2000)
    print(student_info)                           # Output: ('Alex', 22, 'Python')


# Check the data type

    print(type(coordinates))                          # Output: <class 'tuple'>


''' --------------------------------------------------
             set (Set)
    --------------------------------------------------
    Represents an unordered, changeable collection of unique items.
    Sets are enclosed in curly braces { }.
    Sets automatically remove duplicate values.
    Sets do not support indexing or slicing.

 Examples: {1, 2, 3}, {"apple", "banana"}, {10, 20, 30} '''


# Real-world examples of sets

    unique_numbers = {1, 2, 3, 4, 5}             # Unique numbers
    unique_names = {"Alex", "John", "Sarah"}      # Unique names
    student_ids = {101, 102, 103, 104}            # Student IDs
    visited_cities = {"Delhi", "Mumbai", "Pune"}  # Visited cities


# Display the values

    print(unique_numbers)                        # Output: {1, 2, 3, 4, 5}
    print(unique_names)                           # Output: Set of unique names
    print(student_ids)                            # Output: {101, 102, 103, 104}
    print(visited_cities)                         # Output: Set of visited cities


# Check the data type

    print(type(unique_numbers))                       # Output: <class 'set'>


''' --------------------------------------------------
             dict (Dictionary)
    --------------------------------------------------
    Represents a changeable (mutable) collection of key-value pairs.
    Dictionaries are enclosed in curly braces { }.
    Each key must be unique, while values can be duplicated.
    Dictionary values are accessed using their corresponding keys.

 Examples: {"name": "Alex"}, {"age": 25, "city": "Delhi"} '''


# Real-world examples of dictionaries

    student = {
        "name": "Alex",
        "age": 22,
        "course": "Python"
    }                                            # Student information

    product = {
        "name": "Laptop",
        "price": 55000,
        "in_stock": True
    }                                            # Product details

    employee = {
        "id": 101,
        "name": "John",
        "department": "IT"
    }                                            # Employee information


# Display the values

    print(student)                               # Output: {'name': 'Alex', 'age': 22, 'course': 'Python'}
    print(product)                               # Output: {'name': 'Laptop', 'price': 55000, 'in_stock': True}
    print(employee)                              # Output: {'id': 101, 'name': 'John', 'department': 'IT'}


# Check the data type

    print(type(student))                              # Output: <class 'dict'>

    


   
