# Dictionary containing 15 dishes with their prices
menu = {
    "Biriyani": 180,
    "Fried Rice": 120,
    "Noodles": 100,
    "Pizza": 250,
    "Burger": 90,
    "Pasta": 150,
    "Dosa": 60,
    "Idli": 40,
    "Chapati": 50,
    "Chicken Curry": 200,
    "Mutton Curry": 300,
    "Fish Fry": 180,
    "Paneer Butter Masala": 160,
    "Veg Thali": 120,
    "Egg Curry": 110
}

# Ask the user to enter a dish name
dish = input("Enter the dish name: ")

# Convert input to match dictionary key format
dish = dish.title()

# Check if dish is available in the dictionary
if dish in menu:
    print(f"The price of {dish} is ₹{menu[dish]}")
else:
    print("Sorry, this dish is not available in the menu.")