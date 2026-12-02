# Shopping Bill Generator
# Author: Suhani Kesharwani


def get_items():
    """Ask the user for items and return them as a list of tuples."""
    items = []  # empty list to store (name, price, qty) tuples

    while True:
        name = input("Enter item name (or type 'done' to finish): ")

        if name.lower() == "done":
            break

        price = float(input("Enter price of " + name + ": "))
        qty = int(input("Enter quantity of " + name + ": "))

        item = (name, price, qty)  # a tuple
        items.append(item)         # add the tuple to the list

    return items


def main():
    """Main function: program starts here."""
    print("=" * 40)
    print("      WELCOME TO SHOPPING BILL GENERATOR")
    print("=" * 40)

    items = get_items()
    print("Items entered:", items)  # temporary line, just to test


main()