product_set = {"Laptop", "Mobile", "Tablet", "Keyboard", "Mouse",
               "Charger", "Headset", "Monitor", "Printer", "Camera"}

print("\nOriginal Set:", product_set)

product_set.add("Speakers")
print("After Adding:", product_set)

product_set.remove("Tablet")
print("After Removing:", product_set)

electronics = {"Laptop", "Mobile", "Smartwatch"}
print("Union:", product_set.union(electronics))

print("Intersection:", product_set.intersection(electronics))

print("Difference:", product_set.difference(electronics))

print("Iterating Set:")
for p in product_set:
    print(p)
