# Section D - Corrected Food Delivery Bill Program

print("===== FOOD DELIVERY BILL =====")

try:
    number_of_items = int(input("Enter number of food items: "))

    if number_of_items <= 0:
        print("Error: Enter at least one food item.")

    else:
        subtotal = 0
        items = []

        for i in range(number_of_items):
            item_name = input("Enter item name: ").strip()

            if item_name == "":
                print("Error: Item name cannot be empty.")
                break

            price = float(input("Enter price of " + item_name + ": "))

            if price < 0:
                print("Error: Negative prices are not allowed.")
                break

            items.append((item_name, price))
            subtotal += price

        else:
            previous_orders = int(input("Enter number of previous orders: "))

            if previous_orders < 0:
                print("Error: Order count cannot be negative.")

            else:
                gst = subtotal * 0.18
                delivery_fee = 30

                # Corrected loyalty discount condition
                if previous_orders > 5:
                    discount = subtotal * 0.10
                else:
                    discount = 0

                final_amount = subtotal + gst + delivery_fee - discount

                print("\n========== RECEIPT ==========")

                for item_name, price in items:
                    print(item_name, ": Rs", price)

                print("-----------------------------")
                print("Subtotal: Rs", round(subtotal, 2))
                print("GST (18%): Rs", round(gst, 2))
                print("Delivery Fee: Rs", delivery_fee)
                print("Loyalty Discount: Rs", round(discount, 2))
                print("-----------------------------")
                print("Final Amount: Rs", round(final_amount, 2))
                print("=============================")

except ValueError:
    print("Error: Please enter valid numeric values.")
