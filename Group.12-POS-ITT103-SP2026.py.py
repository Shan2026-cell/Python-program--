

import json
import datetime

TAX_RATE = 0.10

products = {
    "Rice": [650.00, 10],
    "Parboiled Rice": [1300.00, 8],
    "Jerk Seasoning": [200.00, 15],
    "Salt": [150.00, 10],
    "Pepper": [150.00, 12],
    "Welch's Jam": [850.00, 6],
    "Peanuts": [300.00, 20],
    "Cornflakes": [900.00, 10],
    "Juice": [250.00, 25],
    "Jerk Chicken": [1200.00, 7],
    "Fries": [400.00, 15]
}

cart = {}


def header(title):
    print("\n" + "═" * 60)
    print(f"{title:^60}")
    print("═" * 60)


def divider():
    print("─" * 60)


def show_products():
    header(" PRICESMART PRODUCT CATALOG")

    print(f"{'No.':<5}{'PRODUCT':<22}{'PRICE':<12}{'STOCK':<10}")
    divider()

    for i, (name, data) in enumerate(products.items(), 1):
        price, stock = data
        print(f"{i:<5}{name:<22}${price:<11.2f}{stock:<10}")

    divider()
    print("0 - Back")


def show_cart():
    header(" CURRENT CART")

    if not cart:
        print("Cart is empty ")
        return

    print(f"{'ITEM':<22}{'QTY':<8}{'TOTAL':<10}")
    divider()

    total = 0

    for item, qty in cart.items():
        price = products[item][0]
        subtotal = price * qty
        total += subtotal
        print(f"{item:<22}{qty:<8}${subtotal:<10.2f}")

    divider()
    print(f"{'TOTAL:':<22}${total:.2f}")


def add_to_cart():
    show_products()

    try:
        choice = int(input("\nSelect product number: "))

        if choice == 0:
            return

        items = list(products.keys())

        if 1 <= choice <= len(items):
            product = items[choice - 1]

            qty = int(input("Enter quantity: "))

            if qty <= 0:
                print(" Invalid quantity")
                return

            if qty > products[product][1]:
                print(" Not enough stock")
                return

            cart[product] = cart.get(product, 0) + qty

            print(f" Added {qty} x {product}")

        else:
            print(" Invalid selection")

    except:
        print(" Invalid input")


def checkout():
    if not cart:
        header("CHECKOUT")
        print("Cart is empty ")
        return

    header("CHECKOUT COUNTER")

    subtotal = sum(products[i][0] * q for i, q in cart.items())
    discount = subtotal * (0.05 if subtotal > 5000 else 0)
    after_discount = subtotal - discount
    tax = after_discount * TAX_RATE
    total = after_discount + tax

    print(f"Subtotal      : ${subtotal:.2f}")
    print(f"Discount      : -${discount:.2f}")
    print(f"Tax (10%)     : ${tax:.2f}")
    print("─" * 60)
    print(f"TOTAL DUE     : ${total:.2f}")

    try:
        payment = float(input("\nEnter payment: $"))

        if payment < total:
            print(" Insufficient payment")
            return

        change = payment - total

        # reduce stock
        for item, qty in cart.items():
            products[item][1] -= qty

        receipt(subtotal, discount, tax, total, payment, change)
        cart.clear()

    except:
        print(" Invalid payment")


def receipt(subtotal, discount, tax, total, payment, change):
    header(" OFFICIAL RECEIPT")

    print(f"Date: {datetime.datetime.now()}")
    divider()

    for item, qty in cart.items():
        price = products[item][0]
        print(f"{item:<22} x{qty:<3} = ${price * qty:.2f}")

    divider()
    print(f"Subtotal   : ${subtotal:.2f}")
    print(f"Discount   : -${discount:.2f}")
    print(f"Tax        : ${tax:.2f}")
    print(f"TOTAL      : ${total:.2f}")
    print(f"Paid       : ${payment:.2f}")
    print(f"Change     : ${change:.2f}")

    divider()
    print("   THANK YOU - COME AGAIN ")


def main():
    while True:
        header(" PRICESMART POS DASHBOARD")

        print("1 * View Products")
        print("2 * Add to Cart")
        print("3 * View Cart")
        print("4 * Checkout")
        print("0 * Exit")

        divider()

        choice = input("Select option → ")

        if choice == "1":
            show_products()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            show_cart()
        elif choice == "4":
            checkout()
        elif choice == "0":
            print("\nSystem closed ")
            break
        else:
            print(" Invalid option")


main()