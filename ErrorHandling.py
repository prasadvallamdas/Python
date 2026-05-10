try:
    total_marks = int(input("Enter total marks: "))
    obtained_marks = int(input("Enter obtained marks: "))
    percentage = (obtained_marks / total_marks) * 100

    print("Percentage:", percentage)

except ZeroDivisionError:
    print("Total marks cannot be zero")

except ValueError:
    print("Please enter valid numbers")

finally:
    print("Program Finished")


#Output:
""" Enter total marks: 500
Enter obtained marks: 470

Percentage: 94.0
Program Finished """