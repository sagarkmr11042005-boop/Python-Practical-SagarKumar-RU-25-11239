# Name: Sagar Kumar
# Roll Number: RU-25-11239
# Unit: 2
# Question Number: 2.1

import math
from datetime import datetime
import billing_utils


# Inventory using nested dictionary
inventory = {
    "P101": {
        "name": "Laptop",
        "price": 45000,
        "stock": 5,
        "category": "Electronics"
    },
    "P102": {
        "name": "Mouse",
        "price": 500,
        "stock": 20,
        "category": "Accessories"
    },
    "P103": {
        "name": "Keyboard",
        "price": 1200,
        "stock": 15,
        "category": "Accessories"
    },
    "P104": {
        "name": "Monitor",
        "price": 8000,
        "stock": 8,
        "category": "Electronics"
    },
    "P105": {
        "name": "Notebook",
        "price": 100,
        "stock": 50,
        "category": "Stationery"
    }
}


# Promotional categories using set
promo_categories = {"Electronics", "Accessories"}


# Shopping cart using list
cart = []


# Display inventory
def show_inventory():

    print("\n========== INVENTORY ==========")

    for code, details in inventory.items():

        print(
            code,
            details["name"],
            "Price:", details["price"],
            "Stock:", details["stock"],
            "Category:", details["category"]
        )


# Add product to cart
def add_to_cart():

    show_inventory()

    code = input("\nEnter product code: ").upper()

    if code not in inventory:
        print("Invalid product code!")
        return

    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Please enter a valid quantity!")
        return

    if quantity <= 0:
        print("Quantity must be positive!")
        return

    if quantity > inventory[code]["stock"]:
        print("Insufficient stock!")
        return

    cart.append({
        "code": code,
        "quantity": quantity
    })

    inventory[code]["stock"] -= quantity

    print("Product added successfully!")


# Display cart
def show_cart():

    if not cart:
        print("\nCart is empty!")
        return

    print("\n========== SHOPPING CART ==========")

    for item in cart:

        code = item["code"]
        quantity = item["quantity"]

        name = inventory[code]["name"]
        price = inventory[code]["price"]

        print(name, "x", quantity, "=", price * quantity)


# Show category operations
def category_operations():

    purchased_categories = set()

    for item in cart:

        code = item["code"]
        category = inventory[code]["category"]

        purchased_categories.add(category)

    print("\nPurchased Categories:", purchased_categories)

    print(
        "Promotional Categories:",
        promo_categories
    )

    print(
        "Eligible Categories:",
        purchased_categories.intersection(promo_categories)
    )

    print(
        "All Categories:",
        purchased_categories.union(promo_categories)
    )


# Main menu
while True:

    print("\n========== RETAIL MANAGEMENT ==========")
    print("1. Show Inventory")
    print("2. Add Product to Cart")
    print("3. View Cart")
    print("4. Category Operations")
    print("5. Generate Invoice")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        show_inventory()

    elif choice == "2":

        add_to_cart()

    elif choice == "3":

        show_cart()

    elif choice == "4":

        category_operations()

    elif choice == "5":

        if not cart:
            print("Cart is empty!")
        else:
            billing_utils.print_invoice(cart, inventory)
            break

    elif choice == "6":

        print("Thank you for visiting!")
        print("Date:", datetime.now())
        break

    else:

        print("Invalid choice! Try again.")