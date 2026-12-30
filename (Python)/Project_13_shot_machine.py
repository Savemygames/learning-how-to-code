import random as random

def get_payout(row:list , bet:int) -> int:

        if row.count("1") == 3:
            return bet * 2
        elif row.count("A") == 3:
            return bet * 10
        elif row.count("/") == 3:
            return bet * 5
        
        return 0
        
def spin() -> list:
    symbols :tuple = ("1" , "A", "/")

    return [random.choice(symbols) for _ in range(len(symbols))]

def print_row(row :list):
    print(" | ".join(row))

def main():
    balacne :int = 100

    print()
    print("Welcome to the shot meachine. And your starting balacne is $100 dollars. \n")
    print(f"Symbols: (1 , A , /) \n")
    pass

    while balacne > 0:
        print()
        bet :str = input("Enter a bet amount: $")
        print()

        if not bet.isdigit():
            print("Enter a whole number.\n ")
            continue

        bet = int(bet)

        if bet > balacne:
            print(f"Invaild funds. Your balacne is ${balacne}. \n ")
            continue

        if bet <= 0:
            print("Bet must be greater than zero.\n ")
            continue

        balacne -= bet

        row = spin()

        print("Spining..\n ")

        print_row(row)
        
        print(f"Your current balacne is ${balacne}. \n")

        payout = get_payout(row , bet)

        if payout > 0:
           balacne += payout
           print(f"You win your payout is ${payout}. And your balacne is ${balacne}.  \n")
           continue

        elif payout <= 0:
            print(f"You lost try again. \n")
            continue
        
if __name__ == "__main__":
    main()
    print("You balacne is to low to keep using the shot_machine. \n")