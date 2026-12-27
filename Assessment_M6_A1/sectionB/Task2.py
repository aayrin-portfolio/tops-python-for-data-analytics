# Task 2: Restaurant Menu Manager

# Creating a menu dictionary
menu = {
    "Pizza": {"price": 250, "category": "Italian"},
    "Pasta": {"price": 180, "category": "Italian"},
    "Burger": {"price": 120, "category": "Fast Food"},
    "Sandwich": {"price": 100, "category": "Fast Food"},
    "Biryani": {"price": 200, "category": "Indian"},
    "Paneer Tikka": {"price": 220, "category": "Indian"}
}


# Function to view all menu items
def view_menu():
    print("\n--------- RESTAURANT MENU ---------")
    print("No.  Dish Name       Price    Category")

    for number, (dish, details) in enumerate(menu.items(), start=1):
        print(number, dish, details["price"], details["category"])


# Function to filter items by category
def filter_category():
    category = input("Enter category: ")

    print("\nItems in", category, "category:")

    found = False

    for dish, details in menu.items():
        if details["category"].lower() == category.lower():
            print(dish, "- Rs", details["price"])
            found = True

    if not found:
        print("Category not found.")


# Function to search for a dish
def search_dish():
    dish_name = input("Enter dish name: ")

    found = False

    for dish, details in menu.items():
        if dish.lower() == dish_name.lower():
            print("Dish:", dish)
            print("Price: Rs", details["price"])
            found = True
            break

    if not found:
        print("Dish not found.")


# Main menu loop
while True:
    print("\n====== RESTAURANT MENU MANAGER ======")
    print("1. View all menu items")
    print("2. Filter items by category")
    print("3. Search for a dish")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        view_menu()

    elif choice == "2":
        filter_category()

    elif choice == "3":
        search_dish()

    elif choice == "0":
        print("Thank you! Exiting the program.")
        break

    else:
        print("Invalid choice. Please try again.")
