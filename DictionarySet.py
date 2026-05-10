mobiles = {
    "iPhone 17": 79000,
    "Samsung S26": 78000,
    "OnePlus 15": 65000
}

print("Mobile Prices")

for mobile, price in mobiles.items():
    print(mobile, ":", price)

# Updating price
mobiles["OnePlus 15"] = 59000
print("\nUpdated Price")
print("OnePlus 15 :", mobiles["OnePlus 15"])

# Set example
brands = {"Apple", "Samsung", "Apple", "OnePlus"}
print("\nAvailable Brands")
print(brands)


#Output:
""" Mobile Prices
    iPhone 17: 79000,
    Samsung S26: 78000,
    OnePlus 15: 59000

Updated Price
OnePlus 15 : 59000

Available Brands
{'Apple', 'Samsung', 'OnePlus'}  """