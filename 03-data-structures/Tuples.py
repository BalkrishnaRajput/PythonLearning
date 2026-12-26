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
    birth_date = (15, 8, 2000,10,50,60)                   # Day, month, and year
    student_info = ("Alex", 22, "Python")        # Student information


# Let us perform Print Function first.... syntax we knows : Print("anything / value")

    print(coordinates)                            # Output: (12.9716, 77.5946)
    print(rgb_color)                              # Output: (255, 100, 50)
    print(birth_date)                             # Output: (15, 8, 2000)
    print(student_info)                           # Output: ('Alex', 22, 'Python')

# type() is a built-in Python function that returns the data type (class) of a given object,
# or dynamically creates a new class when passed three arguments.

''' # Let us check type of it by: type() function... Syntax : type(value) '''

    print(type(coordinates))                          # Output: <class 'tuple'>

# len() is a built-in Python function that returns the total number of items (elements or characters) 
# in an object, such as a string, list, tuple, or dictionary.

''' #Let us check len of tuple: len() function... Syntax : len(value) '''

    print(len(rgb_color))                    # Output: 3

# Indexing in Python is the technique of accessing or modifying a single element within an ordered sequence 
# (such as a list, string, or tuple) by referencing its numerical position inside square brackets (sequence[index]).

''' #Let us do indexing on tuple: sequence[] function... Syntax : sequence[value] '''

    print(birth_date[0])                             # Output: 15

# Slicing in Python is the technique of extracting a specific portion (sub-sequence) of elements from an ordered sequence—like 
# a list, string, or tuple—using the syntax: sequence[start:stop:step] and it stops at n-1.

''' #Let us do slicing on tuple: sequence[start:stop:step] function... Syntax : sequence[start:stop:step] '''

    print(student_info[0:2])                    # Output: ["Alex", 22]
    print(birth_date[0:5:2])                    # Output: (15, 2000, 50)

# Modifying in Python is replacing an existing element in a mutable sequence (like a list) by assigning a new value 
# directly to its index (list[index] = new_value).

'''  tuples are immutable, which means you cannot modify, add, or remove items once a tuple is created. 


     //        What Works vs. What Doesn't on a Tuple         //


    Operation	Works on Tuple?	                 Reason
        
 .count(x)	     ✅ Yes	               Only counts items; does not modify anything
 .index(x)	     ✅ Yes	               Only finds a position; does not modify anything
 x in tuple	     ✅ Yes	               Only checks if an item exists '''


    # --------------------------------------------------
    #          More Tasks You Can Perform on Tuples
    # --------------------------------------------------

# 1. Joining & Repeating tuple (+ and *)
# + combines two tuples into a new tuple; * repeats the tuple elements.

    tuple1 = (1, 2)
    tuple2 = (3, 4)
    
    print(tuple1 + tuple2)                         # Output: (1, 2, 3, 4)
    print(tuple1 * 3)                             # Output: (1, 2, 1, 2, 1, 2)


# 2. Math Functions on Number tumple: min(), max(), sum()
# Useful for finding lowest, highest, and total values in numeric lists.

    marks = (85, 90, 78, 95)
    
    print(min(marks))                            # Output: 78
    print(max(marks))                            # Output: 95
    print(sum(marks))                            # Output: 348


# 3. Looping Through a tuple (for loop)
# Accesses each item one by one to perform an action.

    for item in ("milk", "bread", "eggs"):
        print("Buy:", item)


# 4. Nested tuples (2D tuples)
# A tuple inside another list, accessed using double brackets tuple(row)(col).

        matrix = [,
        [30, 40]
    ]
    print(matrix[1][0])   # Output: 30
                         
