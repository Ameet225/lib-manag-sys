"""
Simple ATM System
A step-by-step ATM program with PIN verification and balance management
"""

def atm_system():
    """
    Simple ATM System
    
    Step 1: Ask user to enter PIN
    Step 2: Verify the PIN
    Step 3: Display menu (Deposit, Withdraw, Check Balance)
    Step 4: Prevent withdrawal if balance is insufficient
    Step 5: Update the balance
    Step 6: Display the final balance
    """
    # Initialize values
    correct_pin = "1234"
    balance = 5000.0
    
    print("=" * 50)
    print("         WELCOME TO ATM")
    print("=" * 50)
    
    # Step 1: Ask user to enter PIN
    entered_pin = input("\nEnter your PIN: ")
    
    # Step 2: Verify PIN
    if entered_pin != correct_pin:
        print("❌ Incorrect PIN! Access Denied.")
        return
    
    print("✅ PIN verified successfully!\n")
    
    # Step 3: Menu loop
    while True:
        print("\n" + "-" * 50)
        print("          MENU")
        print("-" * 50)
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")
        print("-" * 50)
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == "1":
            # Deposit option
            print("\n--- Deposit ---")
            try:
                amount = float(input("Enter amount to deposit: ₹"))
                
                # Validate amount
                if amount <= 0:
                    print("❌ Amount must be greater than 0!")
                    continue
                
                # Step 5: Update balance
                balance += amount
                
                print(f"✅ Deposit successful!")
                print(f"Amount deposited: ₹{amount:.2f}")
                
                # Step 6: Display final balance
                print(f"Current Balance: ₹{balance:.2f}")
            
            except ValueError:
                print("❌ Invalid input! Please enter a valid amount.")
        
        elif choice == "2":
            # Withdraw option
            print("\n--- Withdraw ---")
            try:
                amount = float(input("Enter amount to withdraw: ₹"))
                
                # Validate amount
                if amount <= 0:
                    print("❌ Amount must be greater than 0!")
                    continue
                
                # Step 4: Prevent withdrawal if insufficient balance
                if amount > balance:
                    print(f"❌ Insufficient balance!")
                    print(f"Available balance: ₹{balance:.2f}")
                    print(f"Requested amount: ₹{amount:.2f}")
                    continue
                
                # Step 5: Update balance
                balance -= amount
                
                print(f"✅ Withdrawal successful!")
                print(f"Amount withdrawn: ₹{amount:.2f}")
                
                # Step 6: Display final balance
                print(f"Current Balance: ₹{balance:.2f}")
            
            except ValueError:
                print("❌ Invalid input! Please enter a valid amount.")
        
        elif choice == "3":
            # Check Balance option
            print("\n--- Check Balance ---")
            # Step 6: Display balance
            print(f"✅ Your current balance: ₹{balance:.2f}")
        
        elif choice == "4":
            # Exit option
            print("\n" + "=" * 50)
            print("Thank you for using ATM!")
            print("Goodbye! 👋")
            print("=" * 50 + "\n")
            break
        
        else:
            print("❌ Invalid choice! Please enter 1-4.")


# ==================== ENTRY POINT ====================

if __name__ == "__main__":
    atm_system()
