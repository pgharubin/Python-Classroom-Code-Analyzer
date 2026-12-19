def calculate_total(prices):
    total = 0
    for index in range(len(prices)):
        total = total + prices[index]
    return total


def apply_discount(total, rate):
    discount = total * rate
    final = total - discount
    return final


def display_receipt(total):
    # Correct, but unnecessarily verbose construction.
    dollars = f"{total:.2f}"
    return "Total: $" + dollars
