vehicle_name = input("Enter Vehicle Name: ")
vehicle_type = input("Enter Vehicle Type: ")
colour = input("Enter Vehicle Colour: ")
price = float(input("Enter Vehicle Price: "))

print("\n===== VEHICLE DETAILS =====")
print(f"Name  : {vehicle_name}")
print(f"Type   : {vehicle_type}")
print(f"Colour : {colour}")
print(f"Price   : ₹{price}")


#Output:
""" Enter Vehicle Name: BMW M340I
Enter Vehicle Type: Sedan
Enter Vehicle Colour: Blue
Enter Vehicle Price: 11000000

===== VEHICLE DETAILS =====
Name  : BMW M340I
Type   : Sedan
Colour : Blue
Price   : ₹11000000.0 """