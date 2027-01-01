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


# Let us perform Print Function first.... syntax we knows : Print("anything / value")

    print(student)                               # Output: {'name': 'Alex', 'age': 22, 'course': 'Python'}
    print(product)                               # Output: {'name': 'Laptop', 'price': 55000, 'in_stock': True}
    print(employee)                              # Output: {'id': 101, 'name': 'John', 'department': 'IT'}

# type() is a built-in Python function that returns the data type (class) of a given object,
# or dynamically creates a new class when passed three arguments.

''' # Let us check type of it by: type() function... Syntax : type(value) '''

    print(type(student))                          # Output: <class 'dict'>

# len() is a built-in Python function that returns the total number of items (elements or characters) 
# in an object, such as a string, list, tuple, or dictionary.

''' #Let us check len of list: len() function... Syntax : len(value) '''

    print(len(student))                    # Output: 3

# Indexing in Python is the technique of accessing or modifying a single element within an ordered sequence 
# (such as a list, string, or tuple) by referencing its numerical position inside square brackets (sequence[index]).

''' Let use perfrom some indexing on Dictionaries, while indexing on dict we need key to perfrom indexing on dictionary: syntax dict['key'] '''

    print(student['name'])                        # Output: Alex

# Modifying in Python is replacing an existing element in a mutable sequence (like a list) by assigning a new value 
# directly to its index (list[index] = new_value).

''' #Let us do modification on dictionaries: dictName[key] = new_value function... Syntax : dictName[key] = new_value '''

     student['name'] = 'harry'
     print(student)                               # Output: {'name': 'harry', 'age': 22, 'course': 'Python'}


    # --------------------------------------------------
    #              3 Ways to Add / Update Items in Dict
    # --------------------------------------------------

    Method                          What It Does                                  Example                         Result # Output :

 .update({key: value})    Adds multiple key-value pairs or updates existing ones  student.update({"age": 22})    {'name': 'Rahul', 'age': 22}
 dict[key] = value        Adds a new key or updates an existing key              student["age"] = 22           {'name': 'Rahul', 'age': 22}
 .setdefault(key, value)  Adds a key only if it does not already exist           student.setdefault("age", 22) {'name': 'Rahul', 'age': 22}


    # --------------------------------------------------
    #              Core Dictionary Operations
    # --------------------------------------------------

    Task                 Method / Syntax          What It Does

 Add / Update            dict[key] = value        Adds a new key or updates its value
 Add Multiple            .update(other)           Adds or updates multiple key-value pairs
 Add if Missing          .setdefault(k, v)        Adds key only if it does not exist
 Access Value            dict[key]                Returns the value of the specified key
 Safe Access             .get(key)                Returns value; avoids KeyError if key is missing
 Remove by Key           .pop(key)                Removes key and returns its value
 Remove Last Item        .popitem()               Removes and returns the last inserted key-value pair
 Remove Specific Key     del dict[key]            Deletes a specified key-value pair
 Clear All               .clear()                 Empties the entire dictionary
 Copy                    .copy()                  Creates a shallow copy of the dictionary
 Check Key               key in dict              Checks whether a key exists in the dictionary
 Find Length             len(dict)                Returns the number of key-value pairs
 Get All Keys            .keys()                  Returns all dictionary keys
 Get All Values          .values()                Returns all dictionary values
 Get All Items           .items()                 Returns all key-value pairs


    # --------------------------------------------------
    #              Dictionary View Operations
    # --------------------------------------------------

    Task                 Method / Syntax          What It Does

 Get Keys               .keys()                  Returns all keys
 Get Values             .values()                Returns all values
 Get Key-Value Pairs    .items()                 Returns all key-value pairs
 Convert to List       list(dict.keys())        Converts dictionary keys into a list
 Convert Values        list(dict.values())      Converts dictionary values into a list
 Convert Items         list(dict.items())       Converts key-value pairs into a list of tuples


    # --------------------------------------------------
    #              More Tasks You Can Perform on Dictionaries
    # --------------------------------------------------

# 1. Accessing Dictionary Values
# Uses keys to access their corresponding values.

    student = {
        "name": "Rahul",
        "age": 21,
        "city": "Delhi"
    }

    print(student["name"])                 # Output: Rahul
    print(student.get("age"))              # Output: 21
    print(student.get("marks", 0))         # Output: 0


# 2. Updating Dictionary Values
# Changes the value of an existing key.

    student = {
        "name": "Rahul",
        "age": 21
    }

    student["age"] = 22

    print(student)                         # Output: {'name': 'Rahul', 'age': 22}


# 3. Merging Dictionaries (| Operator)
# Combines two dictionaries into a new dictionary.
# If keys are repeated, values from the right dictionary take priority.

    dict1 = {"name": "Rahul", "age": 21}
    dict2 = {"city": "Delhi", "age": 22}

    print(dict1 | dict2)                   # Output: {'name': 'Rahul', 'age': 22, 'city': 'Delhi'}


# 4. Getting All Keys (.keys())
# Returns all keys present in the dictionary.

    student = {"name": "Rahul", "age": 21, "city": "Delhi"}

    print(student.keys())                 # Output: dict_keys(['name', 'age', 'city'])


# 5. Getting All Values (.values())
# Returns all values present in the dictionary.

    student = {"name": "Rahul", "age": 21, "city": "Delhi"}

    print(student.values())               # Output: dict_values(['Rahul', 21, 'Delhi'])


# 6. Getting All Key-Value Pairs (.items())
# Returns all keys and their corresponding values as pairs.

    student = {"name": "Rahul", "age": 21, "city": "Delhi"}

    print(student.items())                # Output: dict_items([('name', 'Rahul'), ('age', 21), ('city', 'Delhi')])


# 7. Looping Through a Dictionary (for loop)
# Accesses each key one by one.

    student = {"name": "Rahul", "age": 21, "city": "Delhi"}

    for key in student:
        print(key)


# 8. Looping Through Values
# Accesses each value one by one.

    student = {"name": "Rahul", "age": 21, "city": "Delhi"}

    for value in student.values():
        print(value)


# 9. Looping Through Key-Value Pairs
# Accesses both keys and values together.

    student = {"name": "Rahul", "age": 21, "city": "Delhi"}

    for key, value in student.items():
        print(key, ":", value)


# 10. Dictionary Comprehension (Short 1-Line Loop)
# Creates a new dictionary using a loop in one line.

    numbers = [1, 2, 3, 4, 5]

    squares = {n: n * n for n in numbers}

    print(squares)                         # Output: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}


# 11. Nested Dictionaries
# A dictionary inside another dictionary.
# Access values using multiple keys.

    students = {
        "student1": {"name": "Rahul", "age": 21},
        "student2": {"name": "Amit", "age": 22}
    }

    print(students["student1"]["name"])    # Output: Rahul
    print(students["student2"]["age"])     # Output: 22


# 12. Dictionary from Two Lists (zip)
# Combines two lists into key-value pairs.

    keys = ["name", "age", "city"]
    values = ["Rahul", 21, "Delhi"]

    student = dict(zip(keys, values))

    print(student)                         # Output: {'name': 'Rahul', 'age': 21, 'city': 'Delhi'}


# 13. Creating a Dictionary with Default Values (fromkeys)
# Creates a dictionary using given keys and a common default value.

    keys = ["name", "age", "city"]

    student = dict.fromkeys(keys, "Unknown")

    print(student)                         # Output: {'name': 'Unknown', 'age': 'Unknown', 'city': 'Unknown'}


# 14. Sorting a Dictionary
# Sorts dictionary items by keys or values.
# Returns a new dictionary.

    marks = {"Rahul": 85, "Amit": 95, "Vikash": 78}

    print(dict(sorted(marks.items())))                # Sort by keys
    print(dict(sorted(marks.items(), key=lambda x: x[1])))  # Sort by values


# 15. Counting Items Using Dictionary
# Counts how many times each item appears.

    fruits = ["apple", "banana", "apple", "mango", "banana", "apple"]

    count = {}

    for fruit in fruits:
        count[fruit] = count.get(fruit, 0) + 1

    print(count)                         # Output: {'apple': 3, 'banana': 2, 'mango': 1}
