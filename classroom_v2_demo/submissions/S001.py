def calculate_total(prices):
    return sum(prices)


def apply_discount(total, rate):
    return total * (1 - rate)


def display_receipt(total):
    return f"Total: ${total:.2f}"
