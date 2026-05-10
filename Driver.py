import Modular

wins = int(input("Enter wins: "))
draws = int(input("Enter draws: "))

result = Modular.football_points(wins, draws)

print("Team Points:", result)


#Output:
""" Enter wins: 10
Enter draws: 5

Team Points: 35  """