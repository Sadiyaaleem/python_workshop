
product_dict = {
    "Laptop": 50000,
    "Mobile": 20000,
    "Tablet": 15000,
    "Keyboard": 800,
    "Mouse": 500,
    "Charger": 600,
    "Headset": 1200,
    "Monitor": 7000,
    "Printer": 6000,
    "Camera": 25000
}

print("\nOriginal Dictionary:", product_dict)

product_dict["Speakers"] = 3000
print("After Adding:", product_dict)


product_dict["Laptop"] = 55000
print("After Updating Laptop Price:", product_dict)


del product_dict["Mouse"]
print("After Deleting 'Mouse':", product_dict)

print("Price of Monitor:", product_dict["Monitor"])

print("All Keys:", product_dict.keys())


print("All Values:", product_dict.values())


print("All Items:", product_dict.items())


print("Iterating Dictionary:")
for product, price in product_dict.items():
    print(product, ":", price)
