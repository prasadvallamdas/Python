# List of student marks
marks = [85, 72, 90, 67, 30]

print("Student Marks")
print("----------------")

# for loop to access each mark
for mark in marks:

    # Checking pass or fail
    if mark >= 35:
        result = "Pass"
    else:
        result = "Fail"

    print("Marks:", mark, "-", result)

print("----------------")
print("All student records displayed")


#Output:
""" Student Marks
----------------
Marks: 85 - Pass
Marks: 72 - Pass
Marks: 90 - Pass
Marks: 67 - Pass
Marks: 30 - Fail
----------------
All student records displayed """