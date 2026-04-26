def get_price_category(price):
    if price < 50:
        return "Budget"
    elif price < 500:
        return "Mid-range"
    else:
        return "Premium"


def check_stock_level(quantity):
    if quantity >= 10:
        return "OK"
    else:
        return "LOW STOCK - Reorder needed"


def save_product_record(name, price, category, quantity, stock_status):
    with open("inventory.txt", "a", encoding="utf-8") as file:
        file.write(
            f"Product: {name} | "
            f"Price: ₱{price:.2f} | "
            f"Category: {category} | "
            f"Stock: {quantity} | "
            f"Status: {stock_status}\n"
        )


while True:
    product_name = input("Enter product name: ")
    price = float(input("Enter product price (in pesos): "))
    quantity = int(input("Enter quantity in stock: "))

    category = get_price_category(price)
    stock_status = check_stock_level(quantity)

    print("\nPrice Category:", category)
    print("Stock Status:", stock_status)

    save_product_record(product_name, price, category, quantity, stock_status)
    print("Product saved to inventory!\n")

    choice = input("Add another product? (yes/no): ").lower()
    if choice != "yes":
        print("Inventory update complete. Goodbye!")
        break
