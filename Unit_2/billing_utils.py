# Name: Sagar Kumar
# Roll Number: RU-25-11239
# Unit: 2
# Question Number: 2.1

from datetime import datetime


# Calculate bill
def calculate_bill(cart, inventory):

    subtotal = 0

    for item in cart:
        code = item["code"]
        quantity = item["quantity"]

        subtotal += inventory[code]["price"] * quantity

    # Calculate discount
    if subtotal >= 5000:
        discount = subtotal * 0.10
    elif subtotal >= 2000:
        discount = subtotal * 0.05
    else:
        discount = 0

    # Calculate GST
    taxable_amount = subtotal - discount
    gst = taxable_amount * 0.18

    total = taxable_amount + gst

    return subtotal, discount, gst, total


# Print invoice
def print_invoice(cart, inventory):

    subtotal, discount, gst, total = calculate_bill(
        cart, inventory
    )

    print("\n========== RETAIL INVOICE ==========")

    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

    for item in cart:
        code = item["code"]
        quantity = item["quantity"]

        name = inventory[code]["name"]
        price = inventory[code]["price"]

        print(name, "x", quantity, "=", price * quantity)

    print("------------------------------------")
    print("Subtotal:", round(subtotal, 2))
    print("Discount:", round(discount, 2))
    print("GST (18%):", round(gst, 2))
    print("Final Amount:", round(total, 2))

    print("====================================")