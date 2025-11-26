
products = ["Laptop", "Mobile", "Tablet", "Keyboard", "Mouse",
            "Charger", "Headset", "Monitor", "Printer", "Camera"]

print("Original List:", products)

products.append("Speakers")       
products.insert(2, "Smartwatch")  
print("After Adding:", products)


products[0] = "Gaming Laptop"
print("After Updating:", products)


products.remove("Mouse")          
del products[3]                   
print("After Deleting:", products)


print("First Product:", products[0])
print("Last Product:", products[-1])


print("Iterating List:")
for item in products:
    print(item)


products.sort()
print("Sorted List:", products)

products.reverse()
print("Reversed List:", products)
