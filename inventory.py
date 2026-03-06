import csv
import os

FILE_NAME = 'inventory.csv'

# Initialize CSV if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Item', 'Quantity', 'Price', 'Supplier'])

# Functions
def add_item():
    item = input("Item name: ")
    quantity = input("Quantity: ")
    price = input("Price: ")
    supplier = input("Supplier: ")
    with open(FILE_NAME, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([item, quantity, price, supplier])
    print(f"{item} added!\n")

def show_items():
    with open(FILE_NAME, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)

def search_item():
    search = input("Enter item name to search: ")
    found = False
    with open(FILE_NAME, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0].lower() == search.lower():
                print("Found:", row)
                found = True
    if not found:
        print("Item not found.")

def total_value():
    total = 0
    with open(FILE_NAME, 'r') as f:
        reader = csv.reader(f)
        next(reader)  # skip header
        for row in reader:
            total += int(row[1]) * float(row[2])
    print(f"Total inventory value: ${total}")

# Menu
while True:
    print("\nInventory Tracker")
    print("1. Add item")
    print("2. Show all items")
    print("3. Search item")
    print("4. Calculate total value")
    print("5. Exit")
    choice = input("Choose an option: ")
    
    if choice == '1':
        add_item()
    elif choice == '2':
        show_items()
    elif choice == '3':
        search_item()
    elif choice == '4':
        total_value()
    elif choice == '5':
        break
    else:
        print("Invalid choice!")