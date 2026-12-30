
balance :float = 100.0

is_ruuning :bool = True

while is_ruuning:
    def show_balance() -> str:
        return f"Your balance is ${balance}. "

    def deposit() -> float:
        try:
            print()
            amount :float = float(input("Enter a amount to deposit. "))
        except ValueError:
            print()
            print("Invaild number.")
            return 0.0

        if amount > balance:
            print()
            print("Amount can't be greater than balance.")
            return 0.0
        elif amount < 0:
            print()
            print("Amount can't be lower than zero.")
            return 0.0

        return amount
    
    def withdraw() -> float:
        try:
            print()
            amount :float = float(input("Enter a amount to withdraw. "))
        except ValueError:
            print()
            print("Invaild number.")
            return 0.0

        if amount > balance:
            print()
            print("Amount can't be greater than balance.")
            return 0.0
        elif amount < 0:
            print()
            print("Amount can't be lower than zero.")
            return 0.0

        return amount

    print()
    option :str = input("Enter what action do you want to do. available options (Show_balance , Withdraw , Deposit , Leave): ").capitalize()
    
    if option not in ["Show_balance" , "Withdraw" , "Deposit" , "Leave"]:
        print()
        print("Invaild option")

    elif option == "Show_balance":
        print()
        print(show_balance())

    elif option == "Deposit":
        balance = balance + deposit()

    elif option == "Withdraw":
        balance = balance - withdraw()

    elif option == "Leave":
        print()
        print("Have a great day.")
        is_ruuning = False