# Terry Norman
# April 26, 2026
# P5LAB Self-Checkout Simulation
# This program simulates a self-checkout machine and calculates the change that should be given bak to the customer if required.

import random

def disperse_change(change):
    cents = int(round(change * 100))

    dollars = cents // 100
    cents %= 100   

    quarters = cents // 25
    cents %= 25

    dimes = cents // 10
    cents %= 10

    nickels = cents // 5
    cents %=5

    pennies = cents

    print()

    if dollars > 0:
        print(f"{dollars} Dollars")
    if quarters > 0:
        print(f"{quarters} Quarter")
    if dimes > 0:
        print(f"{dimes} Dimes")
    if nickels > 0:
        print(f"{nickels} Nickels")
    if pennies > 0:
        print(f"{pennies} Pennies")

def main():
    total_owned = round(random.uniform(0.01, 100.00), 2)
    print(f"You Owe ${total_owned}")

    cash = float(input("Welcome to Self Checkout. How much cash will you be paying with today?"))

    change = round(cash - total_owned, 2)
    print(f"Change is: ${change}")

    disperse_change(change)


if __name__=="__main__":
    main()