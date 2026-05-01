"""
Inventory Control System:-

1.Add Item
2.View Item
3.Search Item by ID
4.Update Item
5.Delete Delete Item
6.Billing
0.Exit
"""

import pickle
import os

def login():
    print("\n......LOGIN ......")
    Username = input("Username: ")
    Password = input("Password: ")

    if Username == "admin" and Password == "1234567":
        print("Login Successful!\n")
        return True
    else:
        print("Invalid Credentials")
        return False

def AddItem():
    file = open("Inventory.records", 'ab')

    ID = input("Enter Item ID: ")
    Name = input("Enter Item Name: ")
    Category = input("Enter Category: ")
    Quantity = int(input("Enter Quantity: "))
    Price = float(input("Enter Price: "))

    Record = [ID, Name, Category, Quantity, Price]
    pickle.dump(Record, file)

    print("Item Added Successfully")
    file.close()
    input("\n\t Press Enter to Continue...")

def ViewAllItems():
    try:
        file = open("Inventory.records", 'rb')
        print("\t Here is your all Inventory Records")

        while True:
            Record = pickle.load(file)
            print("\n\t   ID        :",Record[0])
            print("\t   Name      :",Record[1])
            print("\t   Category  :",Record[2])
            print("\t   Quanity   :",Record[3])
            print("\t   Price     :",Record[4])
            print("--------------------------")

    except:
        print("\t End of records")

        file.close()
        input("Press Enter to continue...")

def SearchItemById():
    ID = input("Enter Item ID: ")

    try:
        file = open("Inventory.records", 'rb')
        while True:
            Record = pickle.load(file)

            if Record[0] == ID:
                print(f"""
ID        : {Record[0]}
Name      : {Record[1]}
Category  : {Record[2]}
Quantity  : {Record[3]}
Price     : {Record[4]}
-------------------------
""")
                print("Item Found")
                break

    except:
        print("Item not found")

    file.close()
    input("Press Enter to continue...")

def SearchByName():
        name = input("Enter Name: ").lower()
        found = False

        try:
            file = open("Inventory.records", 'rb')
            while True:
                Record = pickle.load(file)

                if Record[1].lower() == name:
                    print(f"""
ID        : {Record[0]}
Name      : {Record[1]}
Category  : {Record[2]}
Quantity  : {Record[3]}
Price     : {Record[4]}
-------------------------
""")
                    print("Item Found")
                    found=True
                    break

        except:
            print("Item not found")

        file.close()
        input("Press Enter to continue...")

def Low_Stock():
        print("\n.....LOW STOCK ITEMS (<5) ....")
        found = False

        try:
            file=open("Inventory.records", 'rb')
            while True:
                Record = pickle.load(file)
                if Record[3] < 5:
                    print(Record)
                    found = True
        except :
            pass

        if not found:
            print("No low stock items")
            
def UpdateItem():
    ID = input("Enter Item ID to update: ")
    found = False

    file = open("Inventory.records", 'rb')
    temp = open("temp.dat", 'wb')

    try:
        while True:
            Record = pickle.load(file)
            if Record[0] == ID:
                print("Old Record:",Record)
                Record[1] = input("Enter New Name: ")
                Record[2] = input("Enter New Category: ")
                Record[3] = int(input("Enter New Quantity: "))
                Record[4] = float(input("Enter New Price: "))
                found = True

            pickle.dump(Record,temp)

    except:
        file.close()
        temp.close()

    if found:
        os.remove("Inventory.records")
        os.rename("temp.dat","Inventory.records")
        print("Updated Successfully")

    else:
        print("Item Not Found")

def DeleteItem():
    ID = input("Enter Item ID to delete: ")
    found = False
    file = open("Inventory.records", 'rb')
    temp = open("temp.dat", 'wb')

    try:
        while True:
            Record = pickle.load(file)
            if Record[0]!= ID:
                pickle.dump(Record, temp)
            else:
                found = True

    except:
        file.close()
        temp.close()

    os.remove("Inventory.records")
    os.rename("temp.dat", "Inventory.records")

    if found:
        print("Item Deleted")
    else :
        print("Item Not Found")

def Billing():
    cart = []
    total = 0
    records=[]

    try:
        file = open("Inventory.records", 'rb')
        while True:
            records.append(pickle.load(file))

    except :
        pass
    file.close()

    while True:
        ID = input("Enter Item ID to add to cart (Press 0 for stop): ")
        if ID == "0":
            break

        found=False

        for Record in records:
            if Record[0] == ID:
                found = True
                qty = int(input("Enter Quantity: "))

                if qty <= Record[3]:
                    amount = qty * Record[4]
                    total = total + amount

                    cart.append([Record[1], qty, amount])

                    Record[3]=Record[3]- qty   
                else:
                    print("Not enough stock!")

        if not found:
            print("Item not found")

    temp = open("temp.dat", 'wb')
    for Record in records:
        pickle.dump(Record, temp)
    temp.close()

    os.remove("Inventory.records")
    os.rename("temp.dat", "Inventory.records")

    print("\n......... BILL .........")
    for item in cart:
        print(f"{item[0]} | Qty: {item[1]} | Amount: {item[2]}")

    print("----------------------")
    print("TOTAL BILL:", total)
    print("=======================")

# Dashboard:

def menu():
    while True:
        print("""\t\t.......INVENTORY SYSTEM .......""")
        print("""
        1. Add Item
        2. View Items
        3. Search Item By ID
        4. Search Item By Name
        5. Low Stock Alert
        6. Update Item
        7. Delete Item
        8. Billing System
        0. Exit"""
        )
        ch = int(input("Enter your choice: "))
        if ch == 1:
            AddItem()
        elif ch == 2:
            ViewAllItems()
        elif ch == 3:
            SearchItemById()
        elif ch == 4:
            SearchByName()
        elif ch == 5:
            Low_Stock()
        elif ch == 6:
            UpdateItem()
        elif ch == 7:
            DeleteItem()
        elif ch == 8:
            Billing()
        elif ch == 0:
            print("Exit...")
            break
        else:
            print("\n\t Wrong Entered\n\t Try Again!")

if login():
    menu()
