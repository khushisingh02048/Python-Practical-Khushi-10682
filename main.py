 
# main.py

import math
import datetime
import billing_utils

cart = []

print("===== RETAIL INVENTORY & BILLING SYSTEM =====")

while True:
    print("\n1. Display Inventory")
    print("2. Add Item to Cart")
    print("3. View Cart")
    print("4. Generate Invoice")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        billing_utils.display_inventory()

    elif choice == "2":
        code = input("Enter Product Code: ")
        quantity = int(input("Enter Quantity: "))
        billing_utils.add_to_cart(cart, code, quantity)

    elif choice == "3":
        print("\n----- SHOPPING CART -----")
        for item in cart:
            print(item)

    elif choice == "4":
        if len(cart) == 0:
            print("Cart is empty.")
        else:
            subtotal, discount, gst, total = billing_utils.calculate_bill(cart)

            print("\n========== INVOICE ==========")
            print("Date & Time:", datetime.datetime.now())

            for item in cart:
                amount = item["price"] * item["quantity"]
                print(item["name"], "x", item["quantity"], "=", amount)

            print("-----------------------------")
            print("Subtotal:", subtotal)
            print("Discount:", discount)
            print("GST (18%):", gst)
            print("Total Amount:", round(total, 2))

            billing_utils.track_categories(cart)

            print("=============================")

            cart.clear()

    elif choice == "5":
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice. Try again.")
