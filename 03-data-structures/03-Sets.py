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


# Let us perform Print Function first.... syntax we knows : Print("anything / value")

    print(unique_numbers)                        # Output: {1, 2, 3, 4, 5}
    print(unique_names)                           # Output: Set of unique names
    print(student_ids)                            # Output: {101, 102, 103, 104}
    print(visited_cities)                         # Output: Set of visited cities

# type() is a built-in Python function that returns the data type (class) of a given object,
# or dynamically creates a new class when passed three arguments.

''' # Let us check type of it by: type() function... Syntax : type(value) '''

    print(type(unique_numbers))                          # Output: <class 'set'>

# len() is a built-in Python function that returns the total number of items (elements or characters) 
# in an object, such as a string, list, tuple, or dictionary.

''' #Let us check len of list: len() function... Syntax : len(value) '''

    print(len(student_marks))                    # Output: 4

# Indexing in Python is the technique of accessing or modifying a single element within an ordered sequence 
# (such as a list, string, or tuple) by referencing its numerical position inside square brackets (sequence[index]).

''' Indexing in set's is not allowed on sets because sets are unordered and have no fixed positions (0, 1, 2), 
    while lookup by value ("apple" in my_set) IS allowed and is actually super fast. '''

# Modifying in Python is replacing an existing element in a mutable sequence (like a list) by assigning a new value 
# directly to its index (list[index] = new_value).

''' #Let us do modification on set: setName.add(value) = new_value function... Syntax : setName.add(value) '''

     setName.add(12)
     print(unique_numbers)                        # Output: {1, 2, 3, 4, 5, 12}


        # --------------------------------------------------
        #              3 Ways to Add Items to Sets
        # --------------------------------------------------

        Method                          What It Does                                  Example                         Result # Output :

    .add(item)          Adds one item to the set                          fruits.add("mango")                 {'apple', 'banana', 'mango'}
    .update(iterable)   Adds multiple items from another iterable         fruits.update(["mango", "kiwi"])    {'apple', 'banana', 'mango', 'kiwi'}


        # --------------------------------------------------
        #              Core Set Operations
        # --------------------------------------------------

        Task                 Method / Syntax          What It Does

     Add item               .add(x)                  Adds one item to the set
     Add multiple items     .update(iterable)        Adds multiple items to the set
     Remove by value        .remove(x)               Removes x; raises KeyError if not found
     Remove safely          .discard(x)              Removes x; does nothing if not found
     Remove random item     .pop()                   Removes and returns an arbitrary item
     Clear all              .clear()                 Empties the entire set
     Copy                   .copy()                  Creates an independent copy of the set
     Check existence        x in set                 Returns True if x exists, otherwise False
     Find length            len(set)                 Returns the number of items in the set


    # --------------------------------------------------
    #              Mathematical Set Operations
    # --------------------------------------------------

    Task                 Method / Syntax          What It Does

 Union                  .union(other)             Combines items from both sets (no duplicates)
 Intersection           .intersection(other)      Returns common items from both sets
 Difference             .difference(other)        Returns items present in first set but not second
 Symmetric Difference  .symmetric_difference()   Returns items present in either set, but not both
 Subset                 .issubset(other)          Checks if all items exist in another set
 Superset               .issuperset(other)        Checks if a set contains all items of another set
 Disjoint               .isdisjoint(other)        Checks if two sets have no common items


        # --------------------------------------------------
        #              More Tasks You Can Perform on Sets
        # --------------------------------------------------

# 1. Joining Sets (| Operator)
# Combines two sets into a new set without duplicate values.

    set1 = {1, 2, 3}
    set2 = {3, 4, 5}

    print(set1 | set2)                   # Output: {1, 2, 3, 4, 5}


# 2. Finding Common Items (& Operator)
# Returns only the items that exist in both sets.

    set1 = {1, 2, 3}
    set2 = {2, 3, 4}

    print(set1 & set2)                   # Output: {2, 3}


# 3. Finding Different Items (- Operator)
# Returns items present in the first set but not in the second.

    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5}

    print(set1 - set2)                   # Output: {1, 2}


# 4. Finding Unique Differences (^ Operator)
# Returns items that exist in either set, but not in both.

    set1 = {1, 2, 3}
    set2 = {3, 4, 5}

    print(set1 ^ set2)                   # Output: {1, 2, 4, 5}


# 5. Removing Duplicate Values
# Converts a list into a set to remove duplicate items.

    numbers = [10, 20, 10, 30, 20, 40]

    unique_numbers = set(numbers)

    print(unique_numbers)                # Output: {10, 20, 30, 40}


# 6. Looping Through a Set (for loop)
# Accesses each item one by one (order is not guaranteed).

    fruits = {"apple", "banana", "cherry"}

    for item in fruits:
        print(item)


# 7. Set Comprehension (Short 1-Line Loop)
# Creates a new set by transforming or filtering existing items.

    numbers = [1, 2, 3, 4, 5]

    squares = {n * n for n in numbers}

    print(squares)                       # Output: {1, 4, 9, 16, 25}


# 8. Subset & Superset
# Checks whether one set is fully contained inside another set.

    A = {1, 2}
    B = {1, 2, 3, 4}

    print(A.issubset(B))                 # Output: True
    print(B.issuperset(A))               # Output: True


# 9. Checking Disjoint Sets
# Checks whether two sets have no common elements.

    A = {1, 2, 3}
    B = {4, 5, 6}

    print(A.isdisjoint(B))               # Output: True
