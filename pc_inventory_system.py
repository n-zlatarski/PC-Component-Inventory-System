inventory = [
    {
        "name": "Intel Core i5-10400F",
        "category": "CPU",
        "price": 120,
        "quantity": 5
    },
    {
        "name": "Radeon RX 6600",
        "category": "GPU",
        "price": 250,
        "quantity": 3
    },
    {
        "name": "Kingston Fury 16GB",
        "category": "RAM",
        "price": 45,
        "quantity": 10
    },
    {
        "name": "Samsung 970 EVO 1TB",
        "category": "SSD",
        "price": 80,
        "quantity": 7
    }
]

print("===== PC COMPONENT INVENTORY =====")

for component in inventory:
    print("Name:", component["name"])
    print("Category:", component["category"])
    print("Price:", component["price"])
    print("Quantity:", component["quantity"])
total_value = 0

for component in inventory:
    total_value += component["price"] * component["quantity"]

print("Total inventory value:", total_value)

new_component = {
    "name": "Corsair 550W PSU",
    "category": "PSU",
    "price": 70,
    "quantity": 4
}

inventory.append(new_component)

categories = set()

for component in inventory:
    categories.add(component["category"])

print("Available categories:", categories)

search_name = input("Enter component name to search: ")

found = False

for component in inventory:
    if search_name.lower() in component["name"].lower():
        print("Product found:", component["name"])
        print("Price:", component["price"])
        print("Quantity:", component["quantity"])
        found = True

if not found:
    print("Product not found.")

total_products = len(inventory)
print("Total products: ", total_products)

total_value = sum(component["price"] * component["quantity"]
                  for component in inventory)
print("Total inventory value:", total_value)

most_expensive = max(inventory, key=lambda component: component["price"])
print("Most expensive component:",
      most_expensive["name"], "-", most_expensive["price"])

cheapest = min(inventory, key=lambda component: component["price"])
print("Cheapest component:", cheapest["name"], "-", cheapest["price"])

total_quantity = sum(component["quantity"] for component in inventory)
print("Total quantity of all components:", total_quantity)
