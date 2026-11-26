# Author: Damilare Adewunmi
# Date: 2024-06-05
# EXCEEDING THE REQUIREMENTS - enhancements added to this program:
#   1. New Year's Sale reminder: prints how many days remain until the
#      sale begins on January 1st.
#   2. Return-by date: prints a date 30 days from today at 9:00 PM.
#   3. Buy one, get one half off on product D083 (1 cup yogurt). For every
#      pair of D083 items, one is full price and one is 50% off. The
#      discount is shown on the receipt. Duplicate lines for the same
#      product in the order are combined so the discount is applied to the
#      customer's full quantity of D083.
#   4. Coupon: prints a coupon for a product that was randomly chosen from
#      the items the customer ordered, so it is always for something they
#      bought.
#   Money is calculated with Decimal (rounded half-up to the cent) to avoid
#   floating point rounding errors.


import csv
import random
from datetime import date, datetime, timedelta
from decimal import ROUND_HALF_UP, Decimal

# Column indexes in products.csv
PRODUCT_NUM_INDEX = 0
NAME_INDEX = 1
PRICE_INDEX = 2

# Column indexes in request.csv
REQ_PRODUCT_NUM_INDEX = 0
REQ_QUANTITY_INDEX = 1

SALES_TAX_RATE = Decimal("0.06")
STORE_NAME = "Alex Farm Market"

BOGO_PRODUCT = "D083"
BOGO_DISCOUNT_RATE = Decimal("0.50")

RETURN_WINDOW_DAYS = 30
COUPON_PERCENTS = [10, 15, 20, 25]


def money(amount):
    """Round a monetary amount to the nearest cent, half-up."""
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)





def read_dictionary(filename, key_column_index):
    """Read a CSV file into a dictionary.

    The key is the value in the column at key_column_index.
    The value is the list of all values in that row.
    The header row is skipped.
    """

    dictionary = {}

    with open(filename, "rt", newline="") as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip the header row
        for row in reader:
            if len(row) != 0:
                key = row[key_column_index]
                dictionary[key] = row

    return dictionary


def main():
    try:
        products_dict = read_dictionary("products.csv", PRODUCT_NUM_INDEX)

        # Read the order, combining repeated lines for the same product.
        order = {}
        with open("request.csv", "rt", newline="") as request_file:
            reader = csv.reader(request_file)
            next(reader)  # skip the header row
            for row in reader:
                if len(row) == 0:
                    continue
                product_num = row[REQ_PRODUCT_NUM_INDEX]
                quantity = int(row[REQ_QUANTITY_INDEX])
                order[product_num] = order.get(product_num, 0) + quantity

        # Look up every product first. A KeyError is raised here, before
        # anything is printed, if the order has an unknown product number.
        lines = []
        for product_num, quantity in order.items():
            product = products_dict[product_num]
            lines.append((product_num, product[NAME_INDEX], quantity,
                          Decimal(product[PRICE_INDEX])))

        print(f"\n{STORE_NAME}")
        print("-" * 44)

        total_items = 0
        subtotal = Decimal("0")
        ordered_names = []

        for product_num, name, quantity, price in lines:
            print(f"{name}: {quantity} @ {price:.2f}")

            total_items += quantity
            subtotal += money(quantity * price)
            ordered_names.append(name)

            # Buy one, get one half off
            if product_num == BOGO_PRODUCT:
                discounted_qty = quantity // 2
                if discounted_qty > 0:
                    sale_price = money(price * (1 - BOGO_DISCOUNT_RATE))
                    discount = money(discounted_qty * price
                                     * BOGO_DISCOUNT_RATE)
                    subtotal -= discount
                    print(f"   BOGO 50% off: {discounted_qty} @ "
                          f"{sale_price:.2f}  (-{discount:.2f})")

        sales_tax = money(subtotal * SALES_TAX_RATE)
        total = subtotal + sales_tax

        print(f"\nNumber of Items: {total_items}")
        print(f"Subtotal: {subtotal:.2f}")
        print(f"Sales Tax ({SALES_TAX_RATE:.0%}): {sales_tax:.2f}")
        print(f"Total: {total:.2f}")
        print(f"\nThank you for shopping at {STORE_NAME}!")

        current_date_and_time = datetime.now()
        print(f"{current_date_and_time:%a %b %d %H:%M:%S %Y}")

        # Return-by date: 30 days from now at 9:00 PM
        return_by = (current_date_and_time
                     + timedelta(days=RETURN_WINDOW_DAYS)).replace(
                         hour=21, minute=0, second=0, microsecond=0)
        print(f"\nReturn by: {return_by:%a %b %d, %Y at %I:%M %p}")

        # Days until the New Year's Sale (January 1)
        today = current_date_and_time.date()
        sale_date = date(today.year, 1, 1)
        if sale_date < today:
            sale_date = date(today.year + 1, 1, 1)
        days_until_sale = (sale_date - today).days
        if days_until_sale == 0:
            print("The New Year's Sale starts today!")
        else:
            day_word = "day" if days_until_sale == 1 else "days"
            print(f"Only {days_until_sale} {day_word} until the "
                  f"New Year's Sale begins!")

        # Coupon for one of the products the customer ordered
        coupon_product = random.choice(ordered_names)
        coupon_percent = random.choice(COUPON_PERCENTS)
        expires = current_date_and_time + timedelta(days=RETURN_WINDOW_DAYS)
        print("\n" + "*" * 44)
        print("  COUPON")
        print(f"  {coupon_percent}% off your next {coupon_product}")
        print(f"  Expires {expires:%b %d, %Y}")
        print("*" * 44)

    except FileNotFoundError as not_found_err:
        print("Error: missing file")
        print(not_found_err)

    except PermissionError as perm_err:
        print("Error: you do not have permission to read the file")
        print(perm_err)

    except KeyError as key_err:
        print(f"Error: unknown product ID in the request file: {key_err}")


if __name__ == "__main__":
    main()