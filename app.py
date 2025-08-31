import os
os.system("cls" if os.name == "nt" else "clear")

balance = 0  # starting balance

while True:
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Savings")
    print("5. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print(f"Your balance is ₱{balance}")

    elif choice == "2":
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            balance += amount
            print(f"₱{amount} deposited successfully!")
        else:
            print("Invalid deposit amount!")

    elif choice == "3":
        amount = float(input("Enter amount to withdraw: "))
        if amount <= balance and amount > 0:
            balance -= amount
            print(f"₱{amount} withdrawn successfully!")
        elif amount <= 0:
            print("Invalid withdrawal amount!")
        else:
            print("Insufficient funds!")

    elif choice == "4":

        savings = balance * 0.05
        balance += savings
        print(f"₱{savings} added to your balance as savings interest!")

    elif choice == "5":
        print("Thank you for using this ATM. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1-4.")
