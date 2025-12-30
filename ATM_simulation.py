# ATM Simulation system

initial_balance = 1000
prdefined_PIN = "1234"  

# check the user's PIN.
def check_pin():
    attempts = 3
    while attempts > 0:
        entered_pin = input("Please enter your PIN: ")
        if entered_pin == prdefined_PIN:
            return True
        else:
            attempts -= 1
            print(f"Incorrect PIN. You have {attempts} attempts left.")
    return False

# check the current balance
def check_balance():
    print(f"Your current balance is: ${initial_balance}")   

# deposit money into the account
def deposit(amount):
    global initial_balance
    if amount > 0:
        initial_balance += amount
        print(f"${amount} deposited successfully.")
    else:
        print("Deposit amount must be positive.")

# withdraw money from the account
def withdraw(amount):
    global initial_balance
    if amount > 0:
        if amount <= initial_balance:
            initial_balance -= amount
            print(f"${amount} withdrawn successfully.")
        else:
            print("Insufficient funds.")
    else:
        print("Withdrawal amount must be positive.")

# display the ATM menu and handle user choices
def atm_menu():
    while True:
        print("\nATM Menu:")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Please select an option (1-4): ")

        if choice == '1':
            check_balance()

        elif choice == '2':
            amount = float(input("Enter amount to deposit: "))
            deposit(amount)

        elif choice == '3':
            amount = float(input("Enter amount to withdraw: "))
            withdraw(amount)
        elif choice == '4':
            print("Thank you for using the ATM. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

# main ATM system function
def atm_system():
    print("\nWelcome to the ATM Simulation!\n")
    pin_attempt = 0

    while pin_attempt < 3:
        entered_pin = input("Please enter your PIN: ")
        if entered_pin == prdefined_PIN:
            print("PIN accepted.")
            atm_menu()
            break
        else:
            pin_attempt += 1
            print(f"Incorrect PIN. You have {3 - pin_attempt} attempts left.")
    
    if pin_attempt == 3:
        print("Too many incorrect attempts. Card blocked.")

if __name__ == "__main__":
    atm_system()

