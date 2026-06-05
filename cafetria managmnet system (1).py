from math import *

# Student Data Arrays
rollNo = [""] * 100
studentName = [""] * 100
totalPurchase = [0.0] * 100
totalPaid = [0.0] * 100
dueAmount = [0.0] * 100

studentCount = 0

# Cafeteria Menu
menuItems = [
    "",
    "Burger",
    "Pizza",
    "Sandwich",
    "Juice",
    "Tea",
    "French Fries",
    "Chicken Roll",
    "Zinger Burger",
    "Shawarma",
    "Coffee",
    "Ice Cream",
    "Pasta",
    "Biryani Plate",
    "Cold Drink",
    "Donut"
]

menuPrices = [
    0, 300, 800, 200, 150, 80,
    250, 180, 450, 220,
    120, 180, 550, 350, 100, 150
]

while True:
    print("\n========================================")
    print(" STUDENT CAFETERIA CREDIT MANAGEMENT")
    print("========================================")
    print("1. Register Student")
    print("2. Search Student")
    print("3. Purchase Items")
    print("4. Pay Due Amount")
    print("5. Show All Students")
    print("6. Student Report")
    print("7. Exit")
    print("========================================")

    choice = int(input("Enter Choice: "))

    if choice == 1:

        if studentCount >= 100:
            print("Student limit reached.")
            continue

        roll = input("Enter Roll Number: ")
        duplicate = False

        for i in range(studentCount):
            if rollNo[i] == roll:
                duplicate = True
                break

        if duplicate:
            print("Roll Number already exists.")
            continue

        name = input("Enter Student Name: ")

        rollNo[studentCount] = roll
        studentName[studentCount] = name

        studentCount += 1

        print("Student Registered Successfully.")

    elif choice == 2:

        roll = input("Enter Roll Number: ")
        found = False

        for i in range(studentCount):
            if rollNo[i] == roll:

                print("\nStudent Found")
                print("Roll No:", rollNo[i])
                print("Name:", studentName[i])
                print("Total Purchase: Rs.", totalPurchase[i])
                print("Total Paid: Rs.", totalPaid[i])
                print("Due Amount: Rs.", dueAmount[i])

                found = True
                break

        if not found:
            print("Student Not Found.")

    elif choice == 3:

        roll = input("Enter Roll Number: ")

        index = -1

        for i in range(studentCount):
            if rollNo[i] == roll:
                index = i
                break

        if index == -1:
            print("Student Not Found.")
            continue

        bill = 0

        while True:

            print("\n------ CAFETERIA MENU ------")

            for i in range(1, 16):
                print(f"{i:2}. {menuItems[i]:18} Rs. {menuPrices[i]}")

            item = int(input("Enter Item Number: "))

            if item < 1 or item > 15:
                print("Invalid Item.")
            else:
                qty = int(input("Enter Quantity: "))
                bill += menuPrices[item] * qty

            more = input("Add More Items? (y/n): ")

            if more.lower() != 'y':
                break

        totalBill = bill + dueAmount[index]

        print("\nCurrent Due: Rs.", dueAmount[index])
        print("Current Bill: Rs.", bill)
        print("Total Payable: Rs.", totalBill)

        paid = float(input("Enter Amount Paid: "))

        if paid < 0:
            paid = 0

        totalPurchase[index] += bill

        if paid >= totalBill:

            change = paid - totalBill

            totalPaid[index] += totalBill
            dueAmount[index] = 0

            print("Payment Complete.")
            print("Change Returned: Rs.", change)

        else:

            totalPaid[index] += paid
            dueAmount[index] = totalBill - paid

            print("Remaining Due: Rs.", dueAmount[index])

    elif choice == 4:

        roll = input("Enter Roll Number: ")

        index = -1

        for i in range(studentCount):
            if rollNo[i] == roll:
                index = i
                break

        if index == -1:
            print("Student Not Found.")
            continue

        print("Current Due: Rs.", dueAmount[index])

        if dueAmount[index] == 0:
            print("No Due Amount.")
            continue

        payment = float(input("Enter Payment Amount: "))

        if payment > dueAmount[index]:
            print("Payment exceeds due amount.")
        else:
            dueAmount[index] -= payment
            totalPaid[index] += payment

            print("Payment Recorded.")
            print("Remaining Due: Rs.", dueAmount[index])

    elif choice == 5:

        if studentCount == 0:
            print("No Students Registered.")
            continue

        print()
        print(f"{'Roll No':<12}{'Name':<25}{'Purchase':<15}{'Paid':<15}{'Due':<15}")
        print("-" * 80)

        for i in range(studentCount):
            print(
                f"{rollNo[i]:<12}"
                f"{studentName[i]:<25}"
                f"{totalPurchase[i]:<15}"
                f"{totalPaid[i]:<15}"
                f"{dueAmount[i]:<15}"
            )

    elif choice == 6:

        grandPurchase = 0
        grandPaid = 0
        grandDue = 0

        for i in range(studentCount):
            grandPurchase += totalPurchase[i]
            grandPaid += totalPaid[i]
            grandDue += dueAmount[i]

        print("\n========== REPORT ==========")
        print("Registered Students :", studentCount)
        print("Total Purchases     : Rs.", grandPurchase)
        print("Total Paid          : Rs.", grandPaid)
        print("Total Due           : Rs.", grandDue)

        print("\nStudents Having Due:")

        for i in range(studentCount):
            if dueAmount[i] > 0:
                print(
                    rollNo[i],
                    "-",
                    studentName[i],
                    "- Due: Rs.",
                    dueAmount[i]
                )

    elif choice == 7:

        print("Thank You For Using The System.")
        break

    else:
        print("Invalid Choice.")