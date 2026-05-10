def check_prime(number):

    if number <= 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True

# Taking input from user
num = int(input("Enter a number: "))

# Calling function
result = check_prime(num)

if result:
    print(num, "is a Prime Number")
else:
    print(num, "is not a Prime Number")


#Output:
"""  Enter a number: 13
13 is a Prime Number  """