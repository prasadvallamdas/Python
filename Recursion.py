def countdown(number):

    if number == 0:
        print("Rocket Launched 🚀")
        return

    print(number)

    countdown(number - 1)

start = int(input("Enter countdown number: "))

# Function call
countdown(start)


#Output:
""" Enter countdown number: 5

5
4
3
2
1

Rocket Launched 🚀  """