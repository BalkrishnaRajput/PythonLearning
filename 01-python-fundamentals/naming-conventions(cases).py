'''

// All Common Python Naming Conventions

    Identifier	        Naming Convention	        Format	                        Example	         Where It's Used
        Variables	         snake_case	             All lowercase, separated by _	    user_name	    Python variables
        Functions	         snake_case	             All lowercase, separated by _	    get_user()      Python functions
        Classes	             PascalCase	             Every word capitalized, no spaces	UserAccount 	Python classes
        Constants	         UPPER_SNAKE_CASE	     All uppercase, separated by _	    MAX_LIMIT	    Python constants
        Internal names  	_leading_underscore	     Starts with a single _	_value	                    Internal or non-public names
        Special methods	    __double_underscore__	 Starts and ends __             	__init__	    Python special methods
        camelCase	        camelCase	First word   lowercase, rest capitalized	    userName	    JavaScript, Java, Swift
        kebab-case	        kebab-case	             All lowercase, separated by -  	user-name	    URLs, CSS, HTML
        flatcase	        flatcase	             All lowercase, no separators	    username	    Short Python package/module names



//  Important rules to remember:

    1. Names are case-sensitive (age and Age are different).
    2. Names cannot start with a digit.
    3. Spaces are not allowed in identifiers.
    4. Python keywords cannot be used as identifiers.
    5. Prefer meaningful names instead of random letters.

    Small distinction: Python doesn't strictly enforce private variables or constants. 
    These naming styles are conventions that programmers follow. '''



# --------------------------------------------------
             Naming Conventions in Python
# --------------------------------------------------
    Naming conventions are guidelines used to name
    variables, functions, classes, and other identifiers.

    Good naming conventions make code easier to read,
    understand, maintain, and manage.


# 1. Variable Naming (snake_case)
# Use lowercase letters and underscores between words.

    first_name = "Alex"
    last_name = "Smith"
    total_marks = 95
    bank_balance = 5000


# 2. Function Naming (snake_case)
# Function names should describe what the function does.

    def calculate_total():
        return 100

    def get_user_name():
        return "Alex"


# 3. Class Naming (PascalCase)
# Start each word with a capital letter.

    class StudentDetails:
        pass

    class BankAccount:
        pass


# 4. Constant Naming (UPPER_CASE)
# Use uppercase letters with underscores between words.

    PI = 3.14159
    MAX_LIMIT = 100
    COMPANY_NAME = "Python Labs"


# 5. Private Naming (Leading Underscore)
# A single leading underscore indicates internal use by convention.

    _temporary_value = 50
    _internal_function = "Private by convention"


# 6. Special Naming (Double Underscores)
# Double leading and trailing underscores are used for
# special methods and attributes defined by Python.

    class Student:
        def __init__(self, name):
            self.name = name

        def __str__(self):
            return self.name


# 7. Invalid Variable Names
# Variable names cannot start with numbers or contain spaces.
# Python keywords cannot be used as variable names.

    # 2name = "Alex"       # Invalid: Starts with a number
    # first name = "Alex"  # Invalid: Contains a space
    # class = "Python"     # Invalid: Reserved keyword
    # user-name = "Alex"   # Invalid: Hyphen is not allowed


# 8. Valid Variable Names

    name = "Alex"
    user_name = "Alex"
    user123 = "Alex"
    _username = "Alex"
    username2 = "Alex"


# Display the values

    print(first_name)          # Output: Alex
    print(total_marks)         # Output: 95
    print(PI)                  # Output: 3.14159
    print(MAX_LIMIT)           # Output: 100
    print(_temporary_value)    # Output: 50


# Check the data type

print(type(first_name))        # Output: <class 'str'>
print(type(total_marks))       # Output: <class 'int'>



