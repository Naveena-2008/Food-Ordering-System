
# FOOD ORDERING SYSTEM
# Python Project

menu = {
    1: {"name": "Burger", "price": 120},
    2: {"name": "Pizza", "price": 250},
    3: {"name": "Sandwich", "price": 100},
    4: {"name": "French Fries", "price": 80},
    5: {"name": "Pasta", "price": 180},
    6: {"name": "Fried Rice", "price": 150},
    7: {"name": "Cold Coffee", "price": 90},
    8: {"name": "Fresh Juice", "price": 70}
}

cart = []

def display_menu():
    print("\n========== FOOD MENU ==========")
    print("No.  Food Item          Price")
    print("--------------------------------")

    for number, item in menu.items():
        print(f"{number}.   {item['name']:<18} Rs.{item['price']}")

    print("--------------------------------")


def add_to_cart():
    display_menu()

    try:
        choice = int(input("\nEnter food item number: "))

        if choice in menu:
            quantity = int(input("Enter quantity: "))

            if quantity > 0:
                item = menu[choice]
                cart.append({
                    "name": item["name"],
                    "price": item["price"],
                    "quantity": quantity
                })

                print(f"\n{item['name']} added to cart successfully!")
            else:
                print("Quantity must be greater than zero.")

        else:
            print("Invalid food item number.")

    except ValueError:
        print("Please enter a valid number.")


def view_cart():
    print("\n========== YOUR CART ==========")

    if not cart:
        print("Your cart is empty.")
        return

    total = 0

    for item in cart:
        amount = item["price"] * item["quantity"]
        total += amount

        print(f"{item['name']} x {item['quantity']} = Rs.{amount}")

    print("--------------------------------")
    print(f"Total Amount: Rs.{total}")


def remove_from_cart():
    if not cart:
        print("\nYour cart is empty.")
        return

    view_cart()

    try:
        choice = int(input("\nEnter item number to remove: "))

        if 1 <= choice <= len(cart):
            removed = cart.pop(choice - 1)
            print(f"{removed['name']} removed from cart.")
        else:
            print("Invalid item number.")

    except ValueError:
        print("Please enter a valid number.")


def place_order():
    if not cart:
        print("\nYour cart is empty. Add items first.")
        return

    print("\n========== ORDER BILL ==========")

    total = 0

    for item in cart:
        amount = item["price"] * item["quantity"]
        total += amount

        print(f"{item['name']} x {item['quantity']} = Rs.{amount}")

    print("--------------------------------")
    print(f"Total Amount: Rs.{total}")

    print("\nOrder placed successfully!")
    print("Thank you for ordering with us!")

    cart.clear()


def main():
    while True:
        print("\n================================")
        print("       FOOD ORDERING SYSTEM")
        print("================================")
        print("1. View Food Menu")
        print("2. Add Food to Cart")
        print("3. View Cart")
        print("4. Remove Item from Cart")
        print("5. Place Order")
        print("6. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                display_menu()

            elif choice == 2:
                add_to_cart()

            elif choice == 3:
                view_cart()

            elif choice == 4:
                remove_from_cart()

            elif choice == 5:
                place_order()

            elif choice == 6:
                print("\nThank you for visiting!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
