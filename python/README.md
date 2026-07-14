# Python programming language cheat sheet

## DATA TYPES

1. Int (1, 2, 3000 etc...)
2. Float (1.0, 3.14 etc...)
3. Bool (True or False)
4. String ("Name", "Text"...)
5. Complex (1+2j)
6. None (represents absence of value)

## COMMENTS

Two ways we can add comments one is using ``` and another is """

```
'''
THIS IS A COMMENT
'''

"""
THIS IS A COMMENT AS WELL
"""

# This is a single line comment
```

## VARIABLES

1. should not start with number
2. should not contain special chars except `underscore` (_)
3. should not contain any kind of spaces
4. Case sensitive (myVar and myvar are different)
5. Can be reassigned to different types

## CONSOLE OUTPUT

If you have to log information onto the console, language provides a `print` statement.

```
name = input("what is your name ?")
print(name)
print(f"Hello, {name}!")  # f-strings for string formatting
print("Hello, {}!".format(name))  # .format() method
```

## ARITHMETIC OPERATORS

> Available operators in the language are +, -, *, /, //, %, **

1. Integer division (//)
2. Modulus Operation (%)
3. Concatenaion (+ operator is polymorphic, if operands are integers it provides sum of the values and if operators are strings it provides concatenated string)
4. Float division (/)
5. Exponent (**)
6. Multiplication (*)
7. Assignment operators (+=, -=, *=, /=, etc.)

## TYPE CONVERSION

One data type can be converted to another

```
a = "42"
b = int(a)

print(a, type(a))
print(b, type(b))

print(bool(""))  # False
print(bool("Hello"))  # True

int("pranava") # Will raise an exception 
```

## CONDITIONS

- Conditional is an expression which evaluates to True or False
- `>, <, >=, <=, == != ` are the operators used to evaluate the expressions
- e.g 2 == 2 (True),  3 < 2 (False)
- ASCII, ord('a') provides ascii value, char(97) returns the ascii char
- `is` and `is not` for identity comparison
- `in` and `not in` for membership testing

## COMPOUND CONDITIONS

- And, Or, Not
- Parentheses can be used for grouping
- Short-circuit evaluation

## CONDITIONALS

- IF
- ELIF
- Else
- Ternary operator: `value_if_true if condition else value_if_false`

## LOOPS

### For Loop
```
for i in range(5):
    print(i)

for item in [1, 2, 3]:
    print(item)

# With enumerate
for index, value in enumerate(['a', 'b', 'c']):
    print(index, value)
```

### While Loop
```
count = 0
while count < 5:
    print(count)
    count += 1
```

### Loop Control
- `break`: Exit the loop
- `continue`: Skip to next iteration
- `else`: Executes when loop completes normally (no break)

## DATA STRUCTURES

### LIST
- DS that stores ordered collection of elements. Can have elements that belong to different data types.
- `in` keyword is used to verify if an element is present in the collection.
- Methods: append(), extend(), insert(), remove(), pop(), index(), count(), sort(), reverse()
- Slicing: list[start:end:step]
- List comprehension: [x**2 for x in range(10)]

### STRINGS
- Immutable sequence of characters
- Methods: upper(), lower(), strip(), split(), join(), replace(), find(), index()
- String formatting: f-strings, .format(), % operator
- Raw strings: r"path\to\file"
- Multiline strings: """...""" or '''...'''

### TUPLES
- Once the tuple if created, we cannot mutate the collection and doing so will raise an exception
- Faster than lists
- Used for fixed data
- Can be used as dictionary keys

### SET
- Is not a ordered collection
- Unique elements
- Methods: add(), remove(), union(), intersection(), difference()
- Set comprehension: {x for x in range(10)}

### Dictionary
- Key-value pairs
- Keys must be immutable
- Methods: keys(), values(), items(), get(), update(), pop()
- Dictionary comprehension: {k: v for k, v in zip(keys, values)}

## FUNCTIONS

```
def function_name(parameters):
    """Docstring"""
    # Function body
    return value

# Default parameters
def greet(name="World"):
    print(f"Hello, {name}!")

# Variable number of arguments
def sum_all(*args):
    return sum(args)

# Keyword arguments
def person_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
```

## CLASSES

```
class MyClass:
    def __init__(self, param1, param2):
        self.param1 = param1
        self.param2 = param2
    
    def method(self):
        return self.param1 + self.param2

    @classmethod
    def class_method(cls):
        return cls.__name__

    @staticmethod
    def static_method():
        return "This is a static method"
```

## EXCEPTION HANDLING

```
try:
    # Code that might raise an exception
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception as e:
    print(f"An error occurred: {e}")
else:
    print("No exceptions occurred")
finally:
    print("This always executes")
```

## FILE HANDLING

```
# Reading
with open('file.txt', 'r') as file:
    content = file.read()

# Writing
with open('file.txt', 'w') as file:
    file.write('Hello, World!')

# Appending
with open('file.txt', 'a') as file:
    file.write('\nNew line')
```

## MODULES AND PACKAGES

```
# Importing
import module_name
from module_name import function_name
from module_name import *

# Creating modules
# Save as mymodule.py
def my_function():
    return "Hello from my module"

# Using
import mymodule
mymodule.my_function()
```

## COMMON BUILT-IN FUNCTIONS

- len(): Length of object
- type(): Type of object
- str(), int(), float(): Type conversion
- range(): Generate sequence of numbers
- input(): Get user input
- print(): Output to console
- sum(): Sum of numbers
- min(), max(): Minimum/maximum value
- sorted(): Sort iterable
- zip(): Combine iterables
- enumerate(): Add counter to iterable
- map(): Apply function to iterable
- filter(): Filter elements
- reduce(): Reduce iterable to single value

