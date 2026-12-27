import json
from pathlib import Path


# JSON file location
FILE_PATH = Path(__file__).with_name("orders.json")


# Function to load existing orders
def load_orders():
    try:
        with open(FILE_PATH, "r") as file:
            orders = json.load(file)
            return orders

    except FileNotFoundError:
        return []


# Function to save orders
def save_orders(orders):
    with open(FILE_PATH, "w") as file:
        json.dump(orders, file, indent=4)


# Function to add a new order
def add_order():

    try:
        # Get customer details
        customer_name = input("Enter customer name: ")

        items_input = input("Enter food items (comma-separated): ")
        items = [item.strip() for item in items_input.split(",")]

        total_amount = float(input("Enter total amount: "))

        order_status = input("Enter order status: ")

        # Load previous orders
        orders = load_orders()

        # Create a new order dictionary
        new_order = {
            "customer_name": customer_name,
            "items": items,
            "total_amount": total_amount,
            "order_status": order_status
        }

        # Add new order to the list
        orders.append(new_order)

        # Save updated orders
        save_orders(orders)

        print("\nOrder added and saved successfully!")

    except ValueError:
        print("\nError: Please enter a valid numeric amount.")


# Function to view all orders
def view_orders():

    try:
        orders = load_orders()

        if not orders:
            print("\nNo orders found.")
        else:
            print("\n========== ORDER HISTORY ==========")

            for index, order in enumerate(orders, start=1):
                print(f"\nOrder {index}")
                print("Customer Name:", order["customer_name"])
                print("Items:", ", ".join(order["items"]))
                print("Total Amount: Rs.", order["total_amount"])
                print("Order Status:", order["order_status"])

            print("\n===================================")

    except FileNotFoundError:
        print("\nNo order history file found.")


# Main program
while True:

    print("\n===== FOOD DELIVERY ORDER SYSTEM =====")
    print("1. Add Order")
    print("2. View Orders")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_order()

    elif choice == "2":
        view_orders()

    elif choice == "0":
        print("Thank you! Exiting program.")
        break

    else:
        print("Invalid choice! Please try again.")
