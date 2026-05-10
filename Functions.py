def calculate_runs(fours, sixes, singles):

    total = (fours * 4) + (sixes * 6) + singles
    return total

# Taking input from user
fours = int(input("Enter number of fours: "))
sixes = int(input("Enter number of sixes: "))
singles = int(input("Enter number of singles: "))

# Calling function
score = calculate_runs(fours, sixes, singles)

print("Total Runs Scored:", score)


#Output:
"""  Enter number of fours: 8
Enter number of sixes: 3
Enter number of singles: 15

Total Runs Scored: 65  """