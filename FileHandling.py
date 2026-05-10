file = open("score.txt", "w")

team = input("Enter team name: ")
score = input("Enter score: ")

file.write("Team: " + team + "\n")
file.write("Score: " + score)
file.close()

print("Score saved successfully")


#Output:
""" Enter team name: Sunrisers Hyderabad
Enter score: 287

Score saved successfully  """