 
# billing_utils.py

# Store inventory using nested dictionary
inventory = {
    "P101": {"name": "Shirt", "price": 800, "stock": 10, "category": "Clothing"},
    "P102": {"name": "Shoes", "price": 1500, "stock": 5, "category": "Footwear"},
    "P103": {"name": "Watch", "price": 2000, "stock": 8, "category": "Accessories"},
    "P104": {"name": "Jeans", "price": 1200, "stock": 6, "category": "Clothing"}
}

# Promotional items
promotional_items = {"P101", "P103"}


# Display inventory
def display_inventory():
    print("\n----- STORE INVENTORY -----")
    for code, item in inventory.items():
        print(code, item)


# Add items to cart
def add_to_cart(cart, code, quantity):
    if code in inventory:
        if quantity > 0 and inventory[code]["stock"] >= quantity:
            cart.append({
                "code": code,
                "name": inventory[code]["name"],
                "price": inventory[code]["price"],
                "quantity": quantity,
                "category": inventory[code]["category"]
            })

            inventory[code]["stock"] -= quantity
            print("Item added to cart successfully.")
        else:
            print("Insufficient stock or invalid quantity.")
    else:
        print("Invalid product code.")


# Calculate billing amount
def calculate_bill(cart):
    subtotal = sum(item["price"] * item["quantity"] for item in cart)

    # Tiered discount
    if subtotal >= 5000:
        discount_rate = 0.15
    elif subtotal >= 3000:
        discount_rate = 0.10
    elif subtotal >= 1000:
        discount_rate = 0.05
    else:
        discount_rate = 0

    discount = subtotal * discount_rate
    taxable_amount = subtotal - discount
    gst = taxable_amount * 0.18
    total = taxable_amount + gst

    return subtotal, discount, gst, total


# Track unique categories and promotional items
def track_categories(cart):
    categories = {item["category"] for item in cart}
    purchased_codes = {item["code"] for item in cart}

    promotional_purchased = purchased_codes.intersection(promotional_items)

    print("\nUnique Categories:", categories)
    print("Promotional Items Purchased:", promotional_purchased)
