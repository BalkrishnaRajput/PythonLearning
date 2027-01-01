    ''' --------------------------------------------------
                 list (List)
        --------------------------------------------------
    Represents an ordered, changeable (mutable) collection of items.
    Lists are enclosed in square brackets [ ].
    Lists allow duplicate values and can store different data types.

 Examples: [1, 2, 3], ["apple", "banana"], [1, "apple", 3.5] '''


#//  today we gonna learn about list and perform various basic tasks to learn more about it, alright.

#let me create a list first 

# Real-world examples of lists

    fruits = ["apple", "banana", "orange"]       # A list of fruits
    student_marks = [85, 90, 78, 95]             # Student marks
    shopping_list = ["milk", "bread", "eggs"]    # Shopping items
    mixed_data = [25, "Python", 3.14, True]      # Different data types


# Let us perform Print Function first.... syntax we knows : Print("anything / value")

    print(fruits)                                # Output: ['apple', 'banana', 'orange']
    print(student_marks)                         # Output: [85, 90, 78, 95]
    print(shopping_list)                         # Output: ['milk', 'bread', 'eggs']
    print(mixed_data)                            # Output: [25, 'Python', 3.14, True]

# type() is a built-in Python function that returns the data type (class) of a given object,
# or dynamically creates a new class when passed three arguments.

''' # Let us check type of it by: type() function... Syntax : type(value) '''

    print(type(fruits))                          # Output: <class 'list'>

# len() is a built-in Python function that returns the total number of items (elements or characters) 
# in an object, such as a string, list, tuple, or dictionary.

''' #Let us check len of list: len() function... Syntax : len(value) '''

    print(len(student_marks))                    # Output: 4

# Indexing in Python is the technique of accessing or modifying a single element within an ordered sequence 
# (such as a list, string, or tuple) by referencing its numerical position inside square brackets (sequence[index]).

''' #Let us do indexing on list: sequence[] function... Syntax : sequence[value] '''

    print(fruits[0])                             # Output: apple

# Slicing in Python is the technique of extracting a specific portion (sub-sequence) of elements from an ordered sequence—like 
# a list, string, or tuple—using the syntax: sequence[start:stop:step] and it stops at n-1.

''' #Let us do slicing on list: sequence[start:stop:step] function... Syntax : sequence[start:stop:step] '''

    print(shopping_list[0:2])                   # Output: ['milk', 'bread']
    print(mixed_data[0:5:2])                    # Output: [25, 3.14]

# Modifying in Python is replacing an existing element in a mutable sequence (like a list) by assigning a new value 
# directly to its index (list[index] = new_value).

''' #Let us do modification on list: list[index] = new_value function... Syntax : list[index] = new_value '''

    student_marks[2] = 92
    print(student_marks)                        # Output: [85, 90, 92, 95]


''' 3 Ways to Add Items


   Method	                          What It Does	                                            Example	                           Result # Output :
   
 .append(item)	         Adds one item to the very end of the list  	                fruits.append("mango")	            ['apple', 'banana', 'cherry', 'mango']
 .insert(index, item)	 Adds one item at a specific position & shifts others right  	fruits.insert(1, "mango")	        ['apple', 'mango', 'banana', 'cherry']
 .extend(list)	         Adds multiple items from another list to the end	            fruits.extend(["mango", "kiwi"])	['apple', 'banana', 'cherry', 'mango', 'kiwi'] 
 
 
 
                  //       Core List Operations      //


    Task	           Method / Syntax	      What It Does	                                              Example (nums = [30, 10, 20, 10])

 Remove by value   .remove(x)	     Deletes the first occurrence of x	                                    nums.remove(10) → [30, 20, 10]
 Remove by index   .pop(i)	         Deletes and returns item at index i (last item if empty)	        nums.pop(0) → returns 30, list becomes [10, 20, 10]
 Clear all	       .clear()	         Empties the entire list	                                        nums.clear() → []
 Sort	          .sort()	         Arranges items in ascending order (reverse=True for descending)	nums.sort() → [10, 10, 20, 30]
 Reverse          .reverse()	     Flips the current order of items in place	                        nums.reverse() → [10, 20, 10, 30]
 Count	          .count(x)	         Counts how many times x appears	                                nums.count(10) → 2
 Find position	  .index(x)	         Returns the index of the first occurrence of x	                    nums.index(20) → 2
 Check existence  x in list      	 Returns True if x is in the list, otherwise False	                20 in nums → True
 Copy	          .copy()	         Creates an independent duplicate of the list	                    b = nums.copy()    '''


    # --------------------------------------------------
    #          More Tasks You Can Perform on Lists
    # --------------------------------------------------

# 1. Joining & Repeating Lists (+ and *)
# + combines two lists into a new list; * repeats the list elements.

    list1 = [1, 2]
    list2 = [3, 4]
    
    print(list1 + list2)                         # Output: [1, 2, 3, 4]
    print(list1 * 3)                             # Output: [1, 2, 1, 2, 1, 2]


# 2. Math Functions on Number Lists: min(), max(), sum()
# Useful for finding lowest, highest, and total values in numeric lists.

    marks = [85, 90, 78, 95]
    
    print(min(marks))                            # Output: 78
    print(max(marks))                            # Output: 95
    print(sum(marks))                            # Output: 348


# 3. Deleting by Index or Slice: del keyword
# Removes an item or a range of items without returning them.

    colors = ["red", "green", "blue", "yellow"]
    del colors[1]                                # Removes 'green'
    print(colors)                                # Output: ['red', 'blue', 'yellow']


# 4. Looping Through a List (for loop)
# Accesses each item one by one to perform an action.

    for item in ["milk", "bread", "eggs"]:
        print("Buy:", item)


# 5. List Comprehension (Short 1-Line Loop)
# Creates a new list by transforming or filtering an existing list in one line.

    numbers = [1, 2, 3, 4, 5]
    squares = [n * n for n in numbers]
    print(squares)                               # Output: [1, 4, 9, 16, 25]


# 6. Nested Lists (2D Lists)
# A list inside another list, accessed using double brackets list[row][col].

    matrix = [,
        [30, 40]
    ]
    print(matrix[1][0])                          # Output: 30









