import datetime
import time 
def display_screen(title, content):
    
    print("\n" + "="*50)
    print(f"|{' ' * ((50 - len(title) - 2) // 2)}{title}{' ' * ((50 - len(title) - 2) // 2)}|")
    print("-" * 50)
    if isinstance(content, list):
        for line in content:
            print(f"| {line:<47}|")
    else:
        print(f"| {content:<47}|")
    print("="*50 + "\n")
    time.sleep(1) 
display_screen("WELCOME TO PYTHON ATM", "Please set up your account.")

while True:
    try:
        new_password = input(">>> Set your  4-digit PIN: ")
        if len(new_password) == 4 and new_password.isdigit():
            password = int(new_password) 
            display_screen("SETUP COMPLETE", "PIN successfully set!")
            break
        else:
            print("Invalid PIN. Please enter exactly 4 digits.")
    except Exception:
        print("Invalid input. Please enter exactly 4 digits.")

balance = 1000  
transaction = []
attempt = 0
max_attempts = 3


while attempt < max_attempts:
    display_screen("ENTER PIN", "Please enter your 4-digit PIN to access.")
    
    try:
        pin = int(input(">>> Enter PIN: "))
    except ValueError:
        pin = -1 
        
    if pin == password:
        display_screen("ACCESS GRANTED", "Welcome! Please select a transaction.")

       
        while True:
            
            menu = [
                "1. CHECK BALANCE",
                "2. DEPOSIT MONEY",
                "3. WITHDRAW MONEY",
                "4. MINI STATEMENT",
                "5. EXIT "
            ]
            display_screen("MAIN MENU", menu)
            
            try:
                choice = int(input(">>> Enter choice (1-5): "))
            except ValueError:
                display_screen("ERROR", "Invalid input. Please enter a number (1-5).")
                continue

            
            if choice == 1:
                display_screen("ACCOUNT BALANCE", f"Current Balance: Rs {balance}")
            
            
            elif choice == 2:
                try:
                    display_screen("DEPOSIT", "Enter amount to deposit:")
                    deposit = int(input(">>> Rs "))
                    if deposit > 0:
                        balance += deposit
                        time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
                        transaction.append((time_str, f"Deposit: +Rs {deposit}", balance))
                        display_screen("SUCCESS", f"Deposit successful! New Balance: Rs {balance}")
                    else:
                        display_screen("ERROR", "Deposit amount must be greater than zero.")
                except ValueError:
                    display_screen("ERROR", "Invalid amount entered.")

            
            elif choice == 3:
                try:
                    display_screen("WITHDRAWAL", "Enter amount to withdraw:")
                    withdraw = int(input(">>> Rs "))
                    if withdraw > 0 and withdraw <= balance:
                        balance -= withdraw
                        time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
                        transaction.append((time_str, f"Withdraw: -Rs {withdraw}", balance))
                        display_screen("SUCCESS", f"Please collect cash. Remaining Balance: Rs {balance}")
                    elif withdraw <= 0:
                         display_screen("ERROR", "Withdrawal amount must be greater than zero.")
                    else:
                        display_screen("FAILURE", "Insufficient funds! Please check your balance.")
                except ValueError:
                    display_screen("ERROR", "Invalid amount entered.")

            
            elif choice == 4:
                if not transaction:
                    display_screen("MINI STATEMENT", "No transactions available yet.")
                else:
                    statement_lines = ["Date & Time | Type | Amount | Current Balance"]
                    
                    last_transactions = transaction[-5:] 
                    for t in last_transactions:
                        statement_lines.append(f"{t[0]} | {t[1]:<16} | Rs {t[2]}")
                    
                    display_screen("MINI STATEMENT ", statement_lines)

            
            elif choice == 5:
                display_screen("THANK YOU", " Please visit again!")
                time.sleep(2)
                break 
            else:
                display_screen("ERROR", "Invalid selection. Please choose 1, 2, 3, 4, or 5.")
        
        break 
    else:
        
        attempt += 1
        remaining = max_attempts - attempt
        
        if remaining > 0:
            display_screen("ACCESS DENIED", f"Incorrect PIN! Attempts remaining: {remaining}")
        else:
            display_screen("ACCOUNT BLOCKED", "Maximum attempts reached. Account temporarily locked.")
            time.sleep(3)
            break 