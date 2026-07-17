"""
Program to check whether a number is even or odd
Author: Python Developer
Description: This program takes user input and determines if it's even or odd
"""

# ==================== METHOD 1: Basic Even/Odd Check ====================

def check_even_odd_basic():
    """
    Basic method to check if a number is even or odd
    Uses modulo operator (%)
    """
    try:
        # Get user input
        number = int(input("Enter a number: "))
        
        # Check if number is even or odd
        if number % 2 == 0:
            print(f"✅ {number} is an EVEN number")
        else:
            print(f"✅ {number} is an ODD number")
    
    except ValueError:
        print("❌ Invalid input! Please enter a valid integer.")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


# ==================== METHOD 2: Using Bitwise Operator ====================

def check_even_odd_bitwise():
    """
    Check if a number is even or odd using bitwise AND operator
    Bitwise AND with 1: if result is 0, number is even; if 1, number is odd
    """
    try:
        number = int(input("Enter a number: "))
        
        # Check using bitwise AND
        if number & 1 == 0:
            print(f"✅ {number} is an EVEN number")
        else:
            print(f"✅ {number} is an ODD number")
    
    except ValueError:
        print("❌ Invalid input! Please enter a valid integer.")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


# ==================== METHOD 3: Return Result ====================

def is_even(number):
    """
    Check if a number is even
    
    Args:
        number (int): The number to check
    
    Returns:
        bool: True if even, False if odd
    """
    if not isinstance(number, int):
        raise TypeError("Input must be an integer")
    
    return number % 2 == 0


def check_even_odd_function():
    """
    Check even/odd using a function
    """
    try:
        number = int(input("Enter a number: "))
        
        if is_even(number):
            print(f"✅ {number} is an EVEN number")
        else:
            print(f"✅ {number} is an ODD number")
    
    except ValueError:
        print("❌ Invalid input! Please enter a valid integer.")
    except TypeError as te:
        print(f"❌ Type Error: {str(te)}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


# ==================== METHOD 4: Multiple Numbers ====================

def check_multiple_numbers():
    """
    Check even/odd for multiple numbers
    """
    try:
        # Get count of numbers
        count = int(input("How many numbers do you want to check? "))
        
        if count <= 0:
            print("❌ Please enter a positive number!")
            return
        
        even_count = 0
        odd_count = 0
        
        # Check each number
        for i in range(count):
            number = int(input(f"Enter number {i+1}: "))
            
            if number % 2 == 0:
                print(f"  ✅ {number} is EVEN")
                even_count += 1
            else:
                print(f"  ✅ {number} is ODD")
                odd_count += 1
        
        # Display summary
        print("\n" + "="*50)
        print(f"Total Even Numbers: {even_count}")
        print(f"Total Odd Numbers: {odd_count}")
        print("="*50)
    
    except ValueError:
        print("❌ Invalid input! Please enter valid integers.")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


# ==================== METHOD 5: List of Numbers ====================

def check_list_of_numbers(numbers):
    """
    Check even/odd for a list of numbers
    
    Args:
        numbers (list): List of integers to check
    
    Returns:
        dict: Dictionary containing even and odd numbers
    """
    result = {"even": [], "odd": []}
    
    for num in numbers:
        if not isinstance(num, int):
            raise TypeError(f"All elements must be integers, got {type(num)}")
        
        if num % 2 == 0:
            result["even"].append(num)
        else:
            result["odd"].append(num)
    
    return result


def display_even_odd_list():
    """
    Display even and odd numbers from a list
    """
    try:
        # Get input
        input_str = input("Enter numbers separated by spaces: ")
        numbers = list(map(int, input_str.split()))
        
        if not numbers:
            print("❌ Please enter at least one number!")
            return
        
        # Check even/odd
        result = check_list_of_numbers(numbers)
        
        # Display results
        print("\n" + "="*50)
        print(f"Even Numbers: {result['even']}")
        print(f"Odd Numbers: {result['odd']}")
        print("="*50)
    
    except ValueError:
        print("❌ Invalid input! Please enter valid integers separated by spaces.")
    except TypeError as te:
        print(f"❌ Type Error: {str(te)}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


# ==================== METHOD 6: Interactive Menu ====================

def display_menu():
    """Display method selection menu"""
    print("\n" + "="*50)
    print("    Even/Odd Checker - Select Method")
    print("="*50)
    print("1. Basic Check (Single Number)")
    print("2. Bitwise Check (Single Number)")
    print("3. Function-based Check")
    print("4. Check Multiple Numbers")
    print("5. Check List of Numbers")
    print("6. Exit")
    print("="*50)


def main():
    """
    Main function with menu-driven interface
    """
    print("\n" + "🎉"*20)
    print("    EVEN/ODD NUMBER CHECKER")
    print("🎉"*20)
    
    while True:
        try:
            display_menu()
            choice = input("Enter your choice (1-6): ")
            
            if choice == '1':
                print("\n--- Method 1: Basic Check ---")
                check_even_odd_basic()
            
            elif choice == '2':
                print("\n--- Method 2: Bitwise Check ---")
                check_even_odd_bitwise()
            
            elif choice == '3':
                print("\n--- Method 3: Function-based Check ---")
                check_even_odd_function()
            
            elif choice == '4':
                print("\n--- Method 4: Check Multiple Numbers ---")
                check_multiple_numbers()
            
            elif choice == '5':
                print("\n--- Method 5: Check List of Numbers ---")
                display_even_odd_list()
            
            elif choice == '6':
                print("\n" + "="*50)
                print("Thank you for using Even/Odd Checker!")
                print("Goodbye! 👋")
                print("="*50 + "\n")
                break
            
            else:
                print("❌ Invalid choice! Please enter a number between 1 and 6.")
        
        except KeyboardInterrupt:
            print("\n\n⚠️ Program interrupted by user!")
            break
        
        except Exception as e:
            print(f"❌ Unexpected error: {str(e)}")


# ==================== QUICK TEST EXAMPLES ====================

def run_examples():
    """
    Run quick examples without user interaction
    """
    print("\n" + "="*50)
    print("    QUICK EXAMPLES")
    print("="*50)
    
    test_numbers = [10, 25, 42, 7, 100, 33, 0, -5, -8]
    
    print("\nExample 1: Individual Number Checks")
    print("-"*50)
    for num in test_numbers:
        status = "EVEN" if num % 2 == 0 else "ODD"
        print(f"{num:>4} is {status}")
    
    print("\nExample 2: Separate Even and Odd")
    print("-"*50)
    evens = [n for n in test_numbers if n % 2 == 0]
    odds = [n for n in test_numbers if n % 2 != 0]
    print(f"Even Numbers: {evens}")
    print(f"Odd Numbers: {odds}")
    
    print("\nExample 3: Count Even and Odd")
    print("-"*50)
    print(f"Total Even: {len(evens)}")
    print(f"Total Odd: {len(odds)}")
    print("="*50 + "\n")


# ==================== ENTRY POINT ====================

if __name__ == "__main__":
    # Uncomment to run examples
    # run_examples()
    
    # Run interactive menu
    main()
