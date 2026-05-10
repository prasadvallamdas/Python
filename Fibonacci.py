def fibonacci(limit):

    first = 0
    second = 1
    print("Fibonacci Series:")

    for i in range(limit):

        print(first, end=" ")
        next_number = first + second
        first = second
        second = next_number

# Taking input from user
n = int(input("Enter limit: "))

# Calling function
fibonacci(n)


#Output:
"""  Enter limit: 10
Fibonacci Series:
0 1 1 2 3 5 8 13 21 34  """