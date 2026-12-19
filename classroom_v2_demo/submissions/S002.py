def calculate_total(prices):
    total = 0
    for price in prices:
        total += price
    return total


def display_receipt(total):
    return f"Total: ${total:.2f}"
