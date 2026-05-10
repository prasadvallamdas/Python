# IPL Team Players

players = ["Samson", "Gaikwad", "Dhoni", "Brevis"]
print("Team Players")

for player in players:
    print(player)

# Adding new player
players.append("Overton")
print("\nUpdated Team")

for player in players:
    print(player)

# Tuple for fixed jersey numbers
jersey_numbers = (11, 18, 7,10)
print("\nJersey Numbers")

for number in jersey_numbers:
    print(number)


#Output:
"""  Team Players
Samson
Gaikwad
Dhoni
Brevis

Updated Team
Samson
Gaikwad
Dhoni
Brevis
Overton

Jersey Numbers
11
18
7 
10  """