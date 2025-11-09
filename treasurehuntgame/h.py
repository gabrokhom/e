
menu = {
    "Margherita": 8.5,
    "Pepperoni": 9.75,
    "Hawaiian": 10.0,
    "Veggie": 9.0,
    "BBQ Chicken": 11.5
}

total = 0

print(" Welcome to Python Pizza Shop! ")

while True:
    print("\nMenu:")
    for pizza, price in menu.items():
        print(f"{pizza} - ${price}")

    choice = input("\nEnter pizza name (or type 'exit' to finish): ").title()

    if choice.lower() == "exit":
        break

    if choice not in menu:
        print("That pizza is not on the menu.")
        continue

    try:
        qty = int(input("How many would you like? "))
    except ValueError:
        print("Please enter a number.")
        continue

    cost = menu[choice] * qty
    total += cost

    print(f"Added {qty} x {choice} = ${cost:.2f}")
    print(f"Running total: ${total:.2f}")

print("\nYour final bill is: ${:.2f}".format(total))
print("Thanks for ordering! ")