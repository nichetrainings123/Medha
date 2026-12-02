"""
What is data type in programming?
In programming, a data type is a classification that specifies 
the type of data that a variable can hold. It defines the kind of values that can be stored 
in a variable and the operations that can be performed on those values. Common data types
 include 
 integers,
floating-point numbers,
characters, 
strings, 
booleans, and more 
complex types like arrays, lists, and objects. 
Each programming language may have its own set of data types and rules for how they are used.

What is Variables in Python?
In Python, a variable is a named location in memory that is used to store data. 
Variables can hold different types of data, such as numbers, strings, lists, and more. 
You can create a variable by assigning a value to it using the equals sign (`=`). 
Two Type of Variables in Python:
1. Local Variables: These are variables that are defined within a function and can only be 
accessed within that function. They are created when the function is called and destroyed when the function exits.
2. Global Variables: These are variables that are defined outside of any function and can be accessed
from anywhere in the code. 
They have a global scope and can be used throughout the program.
For example:

```python
x = 10  # An integer variable
name = "Alice"  # A string variable 
float_num = 3.14  # A floating-point variable
boolean_var = True  # A boolean variable
list_var = [1, 2, 3, 4]  # A list
dict_var = {"key": "value"}  # A dictionary
object_var = SomeClass()  # An object of a class

What is Module in Python?
In Python, a module is a file that contains Python code, which can include functions, classes, and 
variables. Modules allow you to organize your code into separate files, making it easier to manage and
reuse. You can import a module into your program using the `import` statement, 
 which allows you to access the functions and classes defined in that module.
For example, if you have a module named `math_utils.py` with a function `add(a, b)`, you can import it and use the function like this:

What is library in Python?
libraries in Python are collections of pre-written code that provide additional functionality to the 
language. They allow developers to perform complex tasks without having to write code from scratch. 
Libraries can include modules, functions, classes, and methods that can be imported and used in your own
programs.
Python has a rich ecosystem of libraries for various purposes, such as data analysis (Pandas),
machine learning (Scikit-learn), web development (Django), 
and more. You can install third-party libraries using package managers like pip.

What is package manager in Python?
A package manager in Python is a tool that automates the process of installing, upgrading, configuring, and removing software packages. 
The most commonly used package manager in Python is `pip`.
```python
"""

Input and Output in Python
In Python, input and output (I/O) operations are used to interact with the user or other systems.
Print function is used to display output to the console, while the input function is used to
take input from the user.
Syntax for print function:
```python
print(value, ..., sep=' ', end='\n', file=sys.stdout, flush=False)
```

Input function syntax:
```python
a = input("Enter a value: ")
b = int(input("Enter an integer: "))
c = float(input("Enter a floating-point number: ")) 
d =str(input("Enter a string: "))
e = bool(input("Enter a boolean value (True/False): "))
f = list(map(int, input("Enter a list of integers separated by spaces: ").split()))
g = dict(input("Enter key-value pairs separated by spaces (key1 value1 key2 value2 ...): ").split())
h = tuple(map(int, input("Enter a tuple of integers separated by spaces: ").split()))