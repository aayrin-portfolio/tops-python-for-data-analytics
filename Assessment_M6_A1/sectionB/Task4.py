# Task 4: Delivery Rider OOP System

import csv
import os


# Creating Rider class
class Rider:

    def __init__(self, rider_id, name, status="Available", total_deliveries=0):
        self.rider_id = rider_id
        self.name = name
        self.status = status
        self.total_deliveries = total_deliveries

    # Method to assign an order
    def assign_order(self, order_id):
        if self.status == "Available":
            self.status = "On Delivery"
            print("Order", order_id, "assigned to", self.name)
        else:
            print("Rider is currently busy.")

    # Method to complete delivery
    def complete_delivery(self):
        if self.status == "On Delivery":
            self.total_deliveries += 1
            self.status = "Available"
            print("Delivery completed by", self.name)
        else:
            print("No active delivery for this rider.")

    # Method to display rider information
    def display_info(self):
        print("Rider ID:", self.rider_id)
        print("Name:", self.name)
        print("Status:", self.status)
        print("Total Deliveries:", self.total_deliveries)
        print("-----------------------------")


# Function to load riders from CSV
def load_riders():
    riders = []

    if os.path.exists("riders.csv"):
        with open("riders.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                rider = Rider(
                    int(row["rider_id"]),
                    row["name"],
                    row["status"],
                    int(row["total_deliveries"])
                )
                riders.append(rider)

    else:
        riders = [
            Rider(1, "Amit"),
            Rider(2, "Rahul"),
            Rider(3, "Priya")
        ]

    return riders


# Function to save riders to CSV
def save_riders(riders):
    with open("riders.csv", "w", newline="") as file:
        fieldnames = [
            "rider_id",
            "name",
            "status",
            "total_deliveries"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for rider in riders:
            writer.writerow({
                "rider_id": rider.rider_id,
                "name": rider.name,
                "status": rider.status,
                "total_deliveries": rider.total_deliveries
            })


# Main program
riders = load_riders()

while True:

    print("\n===== DELIVERY RIDER SYSTEM =====")
    print("1. Display All Riders")
    print("2. Assign Order")
    print("3. Complete Delivery")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        for rider in riders:
            rider.display_info()

    elif choice == "2":
        rider_id = int(input("Enter Rider ID: "))
        order_id = input("Enter Order ID: ")

        found = False

        for rider in riders:
            if rider.rider_id == rider_id:
                rider.assign_order(order_id)
                found = True
                break

        if not found:
            print("Rider not found.")

    elif choice == "3":
        rider_id = int(input("Enter Rider ID: "))

        found = False

        for rider in riders:
            if rider.rider_id == rider_id:
                rider.complete_delivery()
                found = True
                break

        if not found:
            print("Rider not found.")

    elif choice == "0":
        save_riders(riders)
        print("Rider data saved successfully.")
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Please try again.")
