# Simple Operators Program

# Taking two numbers from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Arithmetic Operators
print("\nArithmetic Operations")

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)

# Comparison Operators
print("\nComparison Operations")

print("num1 > num2 :", num1 > num2)
print("num1 < num2 :", num1 < num2)
print("num1 == num2 :", num1 == num2)

# Logical Operators
print("\nLogical Operations")

print(num1 > 0 and num2 > 0)

# Assignment Operator
print("\nAssignment Operator")
num1 += 5

print("Updated num1:", num1)



#Output:
""" Enter first number: 10
Enter second number: 5

Arithmetic Operations
Addition: 15
Subtraction: 5
Multiplication: 50
Division: 2.0

Comparison Operations
num1 > num2 : True
num1 < num2 : False
num1 == num2 : False

Logical Operations
True

Assignment Operator
Updated num1: 15 """