# Section C - Mini Capstone Project
# Food Delivery Order Management Console

import json
from pathlib import Path


# JSON file will be stored in the same folder as this Python file
FILE_PATH = Path(__file__).with_name("orders.json")


# Creating Order class
class Order:

    def __init__(self, order_id, customer_name, items, total_amount,
                 status="Pending"):
        self.order_id = order_id
        self.customer_name = customer_name
        self.items = items
        self.total_amount = total_amount
        self.status = status

    # Convert object into dictionary for JSON storage
    def to_dict(self):
        return {
            "order_id": self.order_id,
            "customer_name": self.customer_name,
            "items": self.items,
            "total_amount": self.total_amount,
            "status": self.status
        }


# Load existing orders from JSON file
def load_orders():

    try:
        with open(FILE_PATH, "r") as file:
            data = json.load(file)

            orders = []

            for item in data:
                order = Order(
                    item["order_id"],
                    item["customer_name"],
                    item["items"],
                    item["total_amount"],
                    item["status"]
                )
                orders.append(order)

            return orders

    except FileNotFoundError:
        print("No previous order file found. Starting a new system.")
        return []

    except (json.JSONDecodeError, ValueError):
        print("Order file is empty or contains invalid data.")
        return []


# Save orders to JSON file
def save_orders(orders):

    data = [order.to_dict() for order in orders]

    with open(FILE_PATH, "w") as file:
        json.dump(data, file, indent=4)


# Generate the next order ID
def generate_order_id(orders):

    if len(orders) == 0:
        return 1

    return max(order.order_id for order in orders) + 1


# Place a new order
def place_order(orders):

    print("\n----- PLACE NEW ORDER -----")

    customer_name = input("Enter customer name: ").strip()

    if customer_name == "":
        print("Error: Customer name cannot be empty.")
        return

    items_input = input(
        "Enter food items separated by commas: "
    )

    items = [item.strip() for item in items_input.split(",") if item.strip()]

    if len(items) == 0:
        print("Error: Please enter at least one food item.")
        return

    try:
        total_amount = float(input("Enter total amount (Rs): "))

        if total_amount < 0:
            print("Error: Amount cannot be negative.")
            return

    except ValueError:
        print("Error: Please enter a valid numeric amount.")
        return

    order_id = generate_order_id(orders)

    new_order = Order(
        order_id,
        customer_name,
        items,
        total_amount
    )

    orders.append(new_order)

    save_orders(orders)

    print("\nOrder placed successfully!")
    print("Your Order ID is:", order_id)
    print("Order Status:", new_order.status)


# View all orders
def view_orders(orders):

    print("\n---------------- ALL ORDERS ----------------")

    if len(orders) == 0:
        print("No orders available.")
        return

    print(
        f"{'ID':<8}{'Customer':<18}"
        f"{'Items':<10}{'Amount':<14}{'Status'}"
    )

    print("-" * 65)

    for order in orders:

        item_count = len(order.items)

        if order.status.lower() == "delivered":
            status = "\033[92mDelivered\033[0m"
        else:
            status = order.status

        print(
            f"{order.order_id:<8}"
            f"{order.customer_name:<18}"
            f"{item_count:<10}"
            f"Rs {order.total_amount:<10.2f}"
            f"{status}"
        )

    print("-" * 65)


# Search order by ID
def search_order(orders):

    print("\n----- SEARCH ORDER -----")

    try:
        search_id = int(input("Enter Order ID: "))

    except ValueError:
        print("Error: Please enter a valid numeric Order ID.")
        return

    for order in orders:

        if order.order_id == search_id:

            print("\nOrder Found!")
            print("Order ID:", order.order_id)
            print("Customer Name:", order.customer_name)
            print("Items:", ", ".join(order.items))
            print("Total Amount: Rs", order.total_amount)
            print("Status:", order.status)

            return

    print("Order not found.")


# Main program
orders = load_orders()

while True:

    print("\n====== FOOD DELIVERY ORDER SYSTEM ======")
    print("1. Place New Order")
    print("2. View All Orders")
    print("3. Search Order by ID")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        place_order(orders)

    elif choice == "2":
        view_orders(orders)

    elif choice == "3":
        search_order(orders)

    elif choice == "4":
        save_orders(orders)
        print("All orders saved successfully.")
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice. Please select 1, 2, 3 or 4.")
