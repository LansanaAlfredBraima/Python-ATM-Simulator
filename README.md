PRACTICED PROJECT

# Python ATM Simulator

## Overview
The **Python ATM Simulator** is a simple command-line banking system that allows multiple users to securely log in, check balances, deposit and withdraw funds, view transaction history, and undo their last transaction.  
It mimics basic ATM operations for learning and demonstration purposes.


## Features
- **User Authentication** – Login with username and PIN.
- **Check Balance** – View your current account balance.
- **Deposit Money** – Add funds to your account.
- **Withdraw Money** – Remove funds if sufficient balance is available.
- **Transaction History** – View all past deposits and withdrawals.
- **Undo Last Transaction** – Reverse your most recent transaction.
- **Exit Options** – Log out or close the ATM entirely.


## How It Works
1. Run the program.
2. Enter your **username** and **PIN** to log in.
3. Choose an option from the menu:
   - `1` – Check Balance
   - `2` – Deposit
   - `3` – Withdraw
   - `4` – View Transaction History
   - `5` – Undo Last Transaction
   - `6` – Exit
4. Follow on-screen prompts to perform transactions.


## Example Users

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

## Running the Project
Ensure Python 3 is installed on your system.

Save the code to a file named atm.py.

Open your terminal or command prompt and run:

python atm.py

## Notes
This project is for educational purposes only.

All account data is stored in-memory and will reset when the program ends.

To make data persistent, consider integrating a database or saving to a file.

## Author
Lansana Alfred Braima

## Year Published
2025



