inventory = {}

while True:
    print("\n1. Add Product")
    print("2. Update Stock")
    print("3. Low Stock Alert")
    print("4. Generate Report")
    print("5. Exit")

    choice = input("Enter choice: ")

    # Add Product
    if choice == "1":
        product = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))

        inventory[product] = {
            "quantity": quantity,
            "price": price
        }

        print("Product added successfully!")

    # Update Stock
    elif choice == "2":
        product = input("Enter product name: ")
        if product in inventory:
            qty = int(input("Enter quantity to add/remove (+/-): "))
            inventory[product]["quantity"] += qty
            print("Stock updated successfully!")
        else:
            print("Product not found!")

    # Low Stock Alert
    elif choice == "3":
        print("\nLow Stock Products:")
        for product, details in inventory.items():
            if details["quantity"] < 10:
                print(product, "- Only", details["quantity"], "left")

    # Generate Report
    elif choice == "4":
        print("\nInventory Report:")
        total_value = 0
        for product, details in inventory.items():
            value = details["quantity"] * details["price"]
            total_value += value
            print(product, "| Qty:", details["quantity"], "| Price:", details["price"], "| Value:", value)

        print("Total Inventory Value:", total_value)

    # Exit
    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")