"""
ATM System
A complete ATM system with user authentication, balance inquiry, withdrawal, deposit, and transaction history
"""

# ==================== ACCOUNT DATABASE ====================

# Dictionary to store user accounts
# Format: {account_number: {"pin": "1234", "balance": 5000.0, "transactions": []}}
accounts = {
    "1001": {"pin": "1234", "balance": 5000.0, "transactions": []},
    "1002": {"pin": "5678", "balance": 10000.0, "transactions": []},
    "1003": {"pin": "9999", "balance": 3000.0, "transactions": []}
}


# ==================== UTILITY FUNCTIONS ====================

def get_valid_input(prompt, input_type=str):
    """
    Get and validate user input
    
    Args:
        prompt (str): Message to display
        input_type (type): Expected data type
    
    Returns:
        Validated input
    """
    while True:
        try:
            user_input = input(prompt)
            
            if input_type == int:
                return int(user_input)
            elif input_type == float:
                return float(user_input)
            elif input_type == str:
                if not user_input.strip():
                    print("❌ Input cannot be empty!")
                    continue
                return user_input.strip()
            
            return user_input
        
        except ValueError:
            print(f"❌ Invalid input! Please enter a valid {input_type.__name__}.")
        except Exception as e:
            print(f"❌ Error: {str(e)}")


def display_menu():
    """Display ATM menu options"""
    print("\n" + "=" * 50)
    print("            ATM MENU")
    print("=" * 50)
    print("1. Check Balance")
    print("2. Withdraw Cash")
    print("3. Deposit Cash")
    print("4. Transaction History")
    print("5. Change PIN")
    print("6. Exit")
    print("=" * 50)


# ==================== AUTHENTICATION FUNCTIONS ====================

def authenticate_user():
    """
    Authenticate user with account number and PIN
    
    Returns:
        str: Account number if authenticated, None otherwise
    """
    try:
        print("\n" + "=" * 50)
        print("            ATM LOGIN")
        print("=" * 50)
        
        account_number = get_valid_input("Enter Account Number: ", str)
        
        # Check if account exists
        if account_number not in accounts:
            print("❌ Account not found!")
            return None
        
        # Get PIN
        pin = get_valid_input("Enter PIN: ", str)
        
        # Verify PIN
        if accounts[account_number]["pin"] == pin:
            print("✅ Authentication successful!")
            return account_number
        else:
            print("❌ Invalid PIN!")
            return None
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None


# ==================== ACCOUNT OPERATIONS ====================

def check_balance(account_number):
    """
    Display account balance
    
    Args:
        account_number (str): User's account number
    """
    try:
        balance = accounts[account_number]["balance"]
        print("\n" + "-" * 50)
        print(f"Account Number: {account_number}")
        print(f"Current Balance: ₹{balance:.2f}")
        print("-" * 50)
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def withdraw_cash(account_number):
    """
    Withdraw cash from account
    
    Args:
        account_number (str): User's account number
    """
    try:
        print("\n--- Withdraw Cash ---")
        
        # Check current balance
        current_balance = accounts[account_number]["balance"]
        print(f"Current Balance: ₹{current_balance:.2f}")
        
        # Get withdrawal amount
        amount = get_valid_input("Enter amount to withdraw: ₹", float)
        
        # Validate amount
        if amount <= 0:
            print("❌ Amount must be greater than 0!")
            return
        
        if amount > current_balance:
            print(f"❌ Insufficient balance! Available: ₹{current_balance:.2f}")
            return
        
        # Process withdrawal
        accounts[account_number]["balance"] -= amount
        transaction = f"Withdrawal: -₹{amount:.2f}"
        accounts[account_number]["transactions"].append(transaction)
        
        print(f"✅ Withdrawal successful!")
        print(f"Amount withdrawn: ₹{amount:.2f}")
        print(f"New Balance: ₹{accounts[account_number]['balance']:.2f}")
    
    except ValueError:
        print("❌ Invalid amount!")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def deposit_cash(account_number):
    """
    Deposit cash into account
    
    Args:
        account_number (str): User's account number
    """
    try:
        print("\n--- Deposit Cash ---")
        
        # Get current balance
        current_balance = accounts[account_number]["balance"]
        print(f"Current Balance: ₹{current_balance:.2f}")
        
        # Get deposit amount
        amount = get_valid_input("Enter amount to deposit: ₹", float)
        
        # Validate amount
        if amount <= 0:
            print("❌ Amount must be greater than 0!")
            return
        
        # Process deposit
        accounts[account_number]["balance"] += amount
        transaction = f"Deposit: +₹{amount:.2f}"
        accounts[account_number]["transactions"].append(transaction)
        
        print(f"✅ Deposit successful!")
        print(f"Amount deposited: ₹{amount:.2f}")
        print(f"New Balance: ₹{accounts[account_number]['balance']:.2f}")
    
    except ValueError:
        print("❌ Invalid amount!")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def view_transaction_history(account_number):
    """
    Display transaction history
    
    Args:
        account_number (str): User's account number
    """
    try:
        transactions = accounts[account_number]["transactions"]
        
        print("\n" + "-" * 50)
        print(f"Transaction History - Account: {account_number}")
        print("-" * 50)
        
        if not transactions:
            print("No transactions yet!")
        else:
            for i, transaction in enumerate(transactions, 1):
                print(f"{i}. {transaction}")
        
        print("-" * 50)
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def change_pin(account_number):
    """
    Change account PIN
    
    Args:
        account_number (str): User's account number
    """
    try:
        print("\n--- Change PIN ---")
        
        # Verify current PIN
        current_pin = get_valid_input("Enter current PIN: ", str)
        
        if accounts[account_number]["pin"] != current_pin:
            print("❌ Incorrect PIN!")
            return
        
        # Get new PIN
        while True:
            new_pin = get_valid_input("Enter new PIN: ", str)
            
            if len(new_pin) < 4:
                print("❌ PIN must be at least 4 digits!")
                continue
            
            confirm_pin = get_valid_input("Confirm new PIN: ", str)
            
            if new_pin == confirm_pin:
                accounts[account_number]["pin"] = new_pin
                print("✅ PIN changed successfully!")
                break
            else:
                print("❌ PINs do not match!")
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")


# ==================== MAIN PROGRAM ====================

def main():
    """
    Main ATM system
    """
    print("\n" + "🏧" * 25)
    print("  WELCOME TO ATM SYSTEM")
    print("🏧" * 25)
    
    print("\nDemo Accounts:")
    print("  Account 1: 1001 | PIN: 1234 | Balance: ₹5000")
    print("  Account 2: 1002 | PIN: 5678 | Balance: ₹10000")
    print("  Account 3: 1003 | PIN: 9999 | Balance: ₹3000")
    
    while True:
        try:
            # Authenticate user
            account_number = authenticate_user()
            
            if account_number is None:
                retry = get_valid_input("\nTry again? (yes/no): ", str).lower()
                if retry != "yes":
                    break
                continue
            
            # User authenticated - show menu
            while True:
                display_menu()
                choice = get_valid_input("Enter your choice (1-6): ", str)
                
                if choice == "1":
                    check_balance(account_number)
                
                elif choice == "2":
                    withdraw_cash(account_number)
                
                elif choice == "3":
                    deposit_cash(account_number)
                
                elif choice == "4":
                    view_transaction_history(account_number)
                
                elif choice == "5":
                    change_pin(account_number)
                
                elif choice == "6":
                    print("\n" + "=" * 50)
                    print("Thank you for using ATM!")
                    print("Goodbye! 👋")
                    print("=" * 50 + "\n")
                    return
                
                else:
                    print("❌ Invalid choice! Please enter 1-6.")
        
        except KeyboardInterrupt:
            print("\n\n⚠️ ATM Session terminated!")
            break
        
        except Exception as e:
            print(f"❌ Unexpected error: {str(e)}")


# ==================== ENTRY POINT ====================

if __name__ == "__main__":
    main()
