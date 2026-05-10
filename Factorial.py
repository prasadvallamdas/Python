def factorial(number):

    result = 1

    for i in range(1, number + 1):
        result = result * i

    return result

# Taking input from user
num = int(input("Enter a number: "))

# Calling function
ans = factorial(num)

print("Factorial is:", ans)

#Output:
""" Enter a number: 5
Factorial is: 120  """