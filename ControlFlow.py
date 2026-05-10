balance = 50000
withdraw_amt = 20000
pin = 5432
entered_pin = 5432

if entered_pin == pin:

    if withdraw_amt <= balance:
        balance -= withdraw_amt

        print("Transaction Successful")
        print("Remaining Balance:", balance)

    else:
        print("Insufficient Balance")

else:
    print("Invalid PIN")


# Output:
"""  Transaction Successful
Remaining Balance: 30000 """