
# Bakery Inventory System

# Dictionary to store ingredients
# Key = ingredient name
# Value = amount (string, e.g., "10 kilos")
inventory = {}

# Function to add a new ingredient
def add_ingredient():
    name = input("Enter ingredient name: ").strip().lower()  # Convert name to lowercase
    if not name:  # Check if name is empty
        print("Name cannot be empty.")
        return
    amount = input("Enter amount : ").strip()
    if not amount:  # Check if amount is empty
        print("Amount cannot be empty.")
        return
    inventory[name] = amount
    print(f"{name.title()} added with amount {amount}.")

# Function to show all ingredients
def check_all():
    if not inventory:  # If inventory is empty
        print("Inventory is empty.")
    else:
        print("\n--- Current Inventory ---")
        for item, qty in inventory.items():
            print(f"{item.title()}: {qty}")

# Function to update quantity of an ingredient
def update_quantity():
    name = input("Enter ingredient name to update: ").strip().lower()
    if name not in inventory:  # Check if ingredient exists
        print("Ingredient not found.")
        return
    amount = input("Enter new amount: ").strip()
    if not amount:
        print("Amount cannot be empty.")
        return
    inventory[name] = amount
    print(f"{name.title()} updated to {amount}.")

# Function to search for an ingredient
def search_ingredient():
    name = input("Enter ingredient name to search: ").strip().lower()
    if name in inventory:
        print(f"{name.title()}: {inventory[name]}")
    else:
        print("Ingredient not found.")

# 
# Main Program
# 
while True:
    print("\n--- Bakery Inventory Menu ---")
    print("1. Add Ingredient")
    print("2. Check All Ingredients")
    print("3. Update Quantity")
    print("4. Search Ingredient")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        add_ingredient()
    elif choice == "2":
        check_all()
    elif choice == "3":
        update_quantity()
    elif choice == "4":
        search_ingredient()
    elif choice == "5":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")

