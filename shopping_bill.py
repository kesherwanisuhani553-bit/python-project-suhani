# Shopping Bill Generator
# Author: Suhani Kesharwani


def get_items():
    """Ask the user for items and return them as a list of tuples."""
    items = []  # each item is a tuple: (name, price, qty)

    while True:
        name = input("Enter item name (or type 'done' to finish): ")

        if name.lower() == "done":
            break

        try:
            price = float(input("Enter price of " + name + ": "))
            qty = int(input("Enter quantity of " + name + ": "))
        except ValueError:
            print("Please enter numbers only for price and quantity.")
            continue

        if price <= 0 or qty <= 0:
            print("Price and quantity must be positive. Try again.")
            continue

        item = (name, price, qty)  # a tuple
        items.append(item)         # add the tuple to the list

    return items


def calculate_subtotal(items):
    """Return the total price of all items before GST and discount."""
    subtotal = 0
    for name, price, qty in items:  # tuple unpacking
        subtotal = subtotal + (price * qty)
    return subtotal


def calculate_discount(subtotal):
    """10% discount above Rs.1000, 5% above Rs.500, otherwise none."""
    if subtotal >= 1000:
        rate = 10
    elif subtotal >= 500:
        rate = 5
    else:
        rate = 0
    return subtotal * rate / 100


def calculate_gst(amount, rate=18):
    """Return GST (default 18%) on the given amount."""
    return amount * rate / 100


def print_bill(items, subtotal, discount, gst, final_total):
    """Print the full bill in a neat table."""
    print("\n" + "=" * 45)
    print("                 FINAL BILL")
    print("=" * 45)
    print(f"{'Item':<15}{'Price':>8}{'Qty':>6}{'Total':>12}")
    print("-" * 45)

    for name, price, qty in items:
        print(f"{name:<15}{price:>8.2f}{qty:>6}{price * qty:>12.2f}")

    print("-" * 45)
    print(f"{'Subtotal':<29}{subtotal:>16.2f}")
    print(f"{'Discount':<29}{'-' + format(discount, '.2f'):>16}")
    print(f"{'GST (18%)':<29}{gst:>16.2f}")
    print("=" * 45)
    print(f"{'FINAL AMOUNT':<29}{final_total:>16.2f}")
    print("=" * 45)


def main():
    """Main function: program starts here."""
    print("=" * 45)
    print("      WELCOME TO SHOPPING BILL GENERATOR")
    print("=" * 45)

    while True:
        items = get_items()

        if len(items) == 0:
            print("No items entered.")
        else:
            subtotal = calculate_subtotal(items)
            discount = calculate_discount(subtotal)
            after_discount = subtotal - discount
            gst = calculate_gst(after_discount)
            final_total = after_discount + gst
            print_bill(items, subtotal, discount, gst, final_total)

        again = input("\nGenerate another bill? (yes/no): ")
        if again.lower() != "yes":
            break

    print("Thank you for shopping!")


main()