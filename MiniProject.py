# Bus Ticket Booking System

available_seats = 5

while available_seats > 0:
    print("\nAvailable Seats:", available_seats)
    choice = input("Book ticket? (yes/no): ")
    if choice.lower() == "yes":
        available_seats -= 1
        print("Ticket Booked Successfully")
    else:
        break

print("\nBooking Closed")


#Output:
""" Available Seats: 5
Book ticket? (yes/no): yes
Ticket Booked Successfully

Available Seats: 4
Book ticket? (yes/no): yes
Ticket Booked Successfully

Available Seats: 3
Book ticket? (yes/no): no

Booking Closed """