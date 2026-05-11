import csv
from datetime import datetime
MEDICINE_FILE = "medicines.csv"
SUPPLIER_FILE = "suppliers.csv"
SALES_FILE = "sales.csv"

# Lists to store data
medicines = []
suppliers = []
sales = []


def load_data():

    # Load Medicines
    try:
        with open(MEDICINE_FILE, mode="r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["price"] = float(row["price"])
                row["quantity"] = int(row["quantity"])
                medicines.append(row)

    except FileNotFoundError:
        pass

    try:
        with open(SUPPLIER_FILE, mode="r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                suppliers.append(row)

    except FileNotFoundError:
        pass

    try:
        with open(SALES_FILE, mode="r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["total_sale"] = float(row["total_sale"])
                sales.append(row)

    except FileNotFoundError:
        pass

def save_medicines():

    with open(MEDICINE_FILE, mode="w", newline="") as file:

        fieldnames = ["id", "name", "price", "quantity", "expiry"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(medicines)


def save_suppliers():

    with open(SUPPLIER_FILE, mode="w", newline="") as file:

        fieldnames = ["id", "name", "contact", "company"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(suppliers)

def save_sales():

    with open(SALES_FILE, mode="w", newline="") as file:

        fieldnames = ["medicine_id", "quantity", "total_sale", "date"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(sales)


def add_medicine():

    print("\n--- Add Medicine ---")

    medicine = {
        "id": input("Enter Medicine ID: "),
        "name": input("Enter Medicine Name: "),
        "price": float(input("Enter Price: ")),
        "quantity": int(input("Enter Quantity: ")),
        "expiry": input("Enter Expiry Date (YYYY-MM-DD): ")
    }

    medicines.append(medicine)

    save_medicines()

    print(f"Medicine {medicine['name']} added successfully!")


def search_medicine():

    print("\n--- Search Medicine ---")

    search = input("Enter Medicine ID or Name: ").lower()

    for medicine in medicines:

        if medicine["id"].lower() == search or medicine["name"].lower() == search:

            print("\nMedicine Found:")
            print(f"ID: {medicine['id']}")
            print(f"Name: {medicine['name']}")
            print(f"Price: ₹{medicine['price']}")
            print(f"Quantity: {medicine['quantity']}")
            print(f"Expiry: {medicine['expiry']}")

            return

    print("Medicine not found!")


def update_medicine():

    print("\n--- Update Medicine ---")

    medicine_id = input("Enter Medicine ID to Update: ")

    for medicine in medicines:

        if medicine["id"] == medicine_id:

            new_price = input("Enter new Price (leave blank to skip): ")
            new_quantity = input("Enter new Quantity (leave blank to skip): ")
            new_expiry = input("Enter new Expiry Date (leave blank to skip): ")

            if new_price != "":
                medicine["price"] = float(new_price)

            if new_quantity != "":
                medicine["quantity"] = int(new_quantity)

            if new_expiry != "":
                medicine["expiry"] = new_expiry

            save_medicines()

            print(f"\nMedicine {medicine_id} updated successfully!")

            print(
                f"ID: {medicine['id']}, "
                f"Name: {medicine['name']}, "
                f"Price: ₹{medicine['price']}, "
                f"Quantity: {medicine['quantity']}, "
                f"Expiry: {medicine['expiry']}"
            )

            return

    print("Medicine not found!")


def add_supplier():

    print("\n--- Add Supplier ---")

    supplier = {
        "id": input("Enter Supplier ID: "),
        "name": input("Enter Supplier Name: "),
        "contact": input("Enter Contact Number: "),
        "company": input("Enter Company Name: ")
    }

    suppliers.append(supplier)

    save_suppliers()

    print(f"Supplier {supplier['name']} added successfully!")


def calculate_total_sale():

    print("\n--- Calculate Total Sale ---")

    medicine_id = input("Enter Medicine ID: ")
    quantity_sold = int(input("Enter Quantity Sold: "))

    for medicine in medicines:

        if medicine["id"] == medicine_id:

            if medicine["quantity"] >= quantity_sold:

                total_sale = medicine["price"] * quantity_sold

                medicine["quantity"] -= quantity_sold

                sale_record = {
                    "medicine_id": medicine_id,
                    "quantity": quantity_sold,
                    "total_sale": total_sale,
                    "date": datetime.now().strftime("%d-%m-%Y")
                }

                sales.append(sale_record)

                save_sales()
                save_medicines()

                print("\nSale recorded successfully!")
                print(f"Total Sale Value: ₹{total_sale}")

                return

            else:
                print("Insufficient stock!")
                return

    print("Medicine not found!")


def calculate_monthly_sales():

    print("\n--- Calculate Monthly Sales ---")

    month_year = input("Enter Month (MM-YYYY): ")

    total = 0

    for sale in sales:

        sale_date = datetime.strptime(sale["date"], "%d-%m-%Y")

        formatted = sale_date.strftime("%m-%Y")

        if formatted == month_year:
            total += sale["total_sale"]

    print(f"Total Sales for {month_year}: ₹{total}")
load_data()

while True:

    print("\n===== Pharmacy Inventory System =====")
    print("1. Add Medicine")
    print("2. Search Medicine")
    print("3. Update Medicine")
    print("4. Add Supplier")
    print("5. Calculate Total Sale")
    print("6. Calculate Monthly Sales")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_medicine()

    elif choice == "2":
        search_medicine()

    elif choice == "3":
        update_medicine()

    elif choice == "4":
        add_supplier()

    elif choice == "5":
        calculate_total_sale()

    elif choice == "6":
        calculate_monthly_sales()

    elif choice == "7":
        print("Exiting Pharmacy Inventory System. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")