users = {
    "Alfred": {
        "pin": "1234",
        "balance": 500.0,
        "transactions": [("deposit", 200.0), ("withdraw", 100.0)]
    },
    "Nusaibatu": {
        "pin": "0987",
        "balance": 1000.0,
        "transactions": [("deposit", 500.0), ("withdraw", 250.0)]
    }
}

def authenticate_user(username, pin):
    if username in users and users[username]["pin"] == pin:
        return True
    else:
        return False

def check_balance(username):
    print("Current balance: Le", users[username]["balance"])

def deposit(username, amount):
    amount = float(amount)
    users[username]["balance"] += amount
    users[username]["transactions"].append(("deposit", amount))
    print(f"Deposited Le{amount:.2f} successfully.")

def withdraw(username, amount):
    amount = float(amount)
    if amount <= users[username]["balance"]:
        users[username]["balance"] -= amount
        users[username]["transactions"].append(("withdraw", amount))
        print(f"Withdrew Le{amount:.2f} successfully.")
    else:
        print("Insufficient funds")

def view_transactions(username):
    print("Transaction History:")
    for transaction in users[username]["transactions"]:
        transaction_type, amount = transaction
        print(f"{transaction_type.capitalize()} of Le{amount:.2f}")

def undo_last_transaction(username):
    transactions = users[username]["transactions"]
    if transactions:
        transaction_type, amount = transactions.pop()
        if transaction_type == "deposit":
            users[username]["balance"] -= amount
        elif transaction_type == "withdraw":
            users[username]["balance"] += amount
        print(f"Last transaction undone: {transaction_type.capitalize()} of Le{amount:.2f}")
    else:
        print("No transaction to undo.")

# Main ATM Loop
while True:
    print("\n********** WELCOME TO PYTHON BANK **********")
    username = input("Enter username: ")
    pin = input("Enter PIN: ")

    if not authenticate_user(username, pin):
        print("Invalid login.\n")
        continue

    print("Login successful!\n")

    while True:
        print("=========== ATM MENU ===========")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. View Transaction History")
        print("5. Undo Last Transaction")
        print("6. Exit")

        choice = input("Enter choice (1-6): ")

        if choice == "1":
            check_balance(username)
        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            deposit(username, amount)
        elif choice == "3":
            amount = float(input("Enter withdraw amount: "))
            withdraw(username, amount)
        elif choice == "4":
            view_transactions(username)
        elif choice == "5":
            undo_last_transaction(username)
        elif choice == "6":
            print("Thank you for banking with us.\n")
            break
        else:
            print("Invalid choice.\n")

    close = input("Do you want to exit the ATM entirely? (yes/no): ").lower()
    if close == "yes":
        print("Goodbye.")
        break
    else:
        continue