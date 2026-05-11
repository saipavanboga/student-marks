inventory = {
    "M101": {
        "name": "Paracetamol",
        "price": 20,
        "stock": 50
    },
    "M102": {
        "name": "Amoxicillin",
        "price": 50,
        "stock": 30
    },
    "M103": {
        "name": "Cough Syrup",
        "price": 80,
        "stock": 20
    }
}

monthly_sales = 0

def display_medicines():
    print("\nAvailable Medicines")
    print("------------------------------------------")
    print("ID\tName\t\tPrice\tStock")

    for med_id, details in inventory.items():
        print(f"{med_id}\t{details['name']}\t₹{details['price']}\t{details['stock']}")
def generate_bill():
    global monthly_sales

    customer_name = input("\nEnter Customer Name: ")

    num = int(input("Enter number of medicines to buy: "))

    bill_items = []
    grand_total = 0

    for i in range(num):

        med_id = input("\nEnter Medicine ID: ")

        if med_id in inventory:

            quantity = int(input("Enter Quantity: "))

            medicine = inventory[med_id]

            if quantity <= medicine["stock"]:

                total = quantity * medicine["price"]

                medicine["stock"] -= quantity

               
                bill_items.append({
                    "name": medicine["name"],
                    "qty": quantity,
                    "price": medicine["price"],
                    "total": total
                })

                grand_total += total

            else:
                print("Insufficient stock available!")

        else:
            print("Medicine ID not found!")

    print("\n")
    print("========== CUSTOMER BILL ==========")
    print(f"Customer Name: {customer_name}")
    print("-----------------------------------------------")
    print("Medicine\tQty\tPrice\tTotal")
    print("-----------------------------------------------")

    for item in bill_items:
        print(f"{item['name']}\t{item['qty']}\t₹{item['price']}\t₹{item['total']}")

    print("-----------------------------------------------")
    print(f"Grand Total: ₹{grand_total}")
    print("===============================================")

    monthly_sales += grand_total

    print("\nSale recorded successfully!")

def calculate_monthly_sales():
    print(f"\nTotal Monthly Sales: ₹{monthly_sales}")

while True:

    print("\n===== Pharmacy Inventory System =====")
    print("1. Display Medicines")
    print("2. Sell Medicines & Generate Bill")
    print("3. Calculate Monthly Sales")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_medicines()

    elif choice == "2":
        generate_bill()

    elif choice == "3":
        calculate_monthly_sales()

    elif choice == "4":
        print("Exiting System...")
        break

    else:
        print("Invalid choice! Please try again.")