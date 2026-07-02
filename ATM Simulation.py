balance = float(input("Enter your intial balance:"))

while True:
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter your choice: ")  

    if choice == "1":  
        print("Current Balance: ₹", balance)  

    elif choice == "2":  
        amount = float(input("Enter deposit amount: ₹"))  
        balance = balance + amount  
        print("₹", amount, "deposited successfully.")  
        print("Updated Balance: ₹", balance)  

    elif choice == "3":  
        amount = float(input("Enter withdrawal amount: ₹"))  

        if amount <= balance:  
            balance = balance - amount  
            print("Please collect your cash.")  
            print("Remaining Balance: ₹", balance)  
        else:  
            print("Insufficient Balance!")  

    elif choice == "4":  
        print("Thank you for using the ATM!")  
        break  

    else:  
        print("Invalid choice. Please try again.")

