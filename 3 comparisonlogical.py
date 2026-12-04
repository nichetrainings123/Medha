"""Comparison and Logical Operators in Python"""
"""
Comaparison Operators: compare the values of two operands and return a boolean value (True or False) based on the comparison.
There output is always a boolean value.
There are six comparison operators in Python:
== : Equal to Output is True if both operands are equal, otherwise False.
!= : Not equal to Output is True if both operands are not equal, otherwise False.
< : Less than Output is True if the left operand is less than the right operand, otherwise False.
> : Greater than Output is True if the left operand is greater than the right operand, otherwise False.
<= : Less than or equal to Output is True if the left operand is less than or equal to the right operand, otherwise False.
>= : Greater than or equal to Output is True if the left operand is greater than or equal to the right operand, otherwise False.
"""
a =10
b =10
print(a==b) # True
print(a!=b) # False
print(a<b) # False
print(a>b) # False
print(a<=b) # True
print(a>=b) # True

"""
Logical Operators: are used to combine conditional statements and return a boolean value (True or False) based on the evaluation 
of the conditions we can print the output as statment.

Types of Logical Operators in python:
and : Returns True if both statements are true, otherwise False.
or : Returns True if at least one of the statements is true, otherwise False.
not : Returns True if the statement is false, otherwise False.

Truth Table for Logical Operators:
and:
1. AND Operator (and)
Returns True only when both conditions are True.
A	B	A and B
True	True	True
True	False	False
False	True	False
False	False	False
2. OR Operator (or)
Returns True when at least one condition is True.
A	B	A or B
True	True	True
True	False	True
False	True	True
False	False	False
3. NOT Operator (not)
Reverses the Boolean value.
A	not A
True	False
False	True

Conditional Statements in Python:
Conditional statements are used to perform different actions based on different conditions.
They control the flow of execution in a program by allowing the program to make decisions based on certain conditions.
Types of Conditional Statements in Python:
if statement: The if statement is used to test a condition and execute a block of code if the condition is true.
elif statement: The elif statement is used to test multiple conditions. It allows you to check additional conditions 
if the previous ones were false.
else statement: The else statement is used to execute a block of code if none of the previous conditions were true.
Nested if statements: You can also nest if statements within each other to create more complex decision-making structures.
short-hand if-else (ternary operator): Python also supports a shorthand way of writing if-else statements using the ternary operator.
Ternary operator syntax: `value_if_true if condition else value_if_false`
"""