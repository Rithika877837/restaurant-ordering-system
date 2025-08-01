# Define the menu
menu = {
    'pizza': 60,
    'pasta': 50,
    'burger': 80,
    'salad': 55,
    'coffee': 20,
    'tea': 20,
}

# Display welcome message and menu
print("Welcome to the ABC Restaurant")
print("\nMenu:")
for item, price in menu.items():
    print(f"{item}: ₹{price}")

# Initialize total
order_total = 0

# Loop to keep adding items
while True:
    item = input("\nEnter the name of the item you want to order: ").lower().strip()
    
    if item in menu:
        order_total += menu[item]
        print(f"'{item}' has been added to your order.")
    else:
        print(f"Sorry, '{item}' is not available in our menu.")

    # Validate user response for continuation
    while True:
        another = input("Do you want to add another item? (yes/no): ").strip().lower()
        if another in ["yes", "no"]:
            break
        else:
            print("Invalid input. Please type 'yes' or 'no'.")

    if another == "no":
        break

# Final bill
print(f"\nThank you for ordering!")
print(f"The total amount to pay is: ₹{order_total}")


