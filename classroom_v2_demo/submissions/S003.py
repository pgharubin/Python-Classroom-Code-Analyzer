def calculate_total(prices):
    return sum(prices)


def apply_discount(total, rate):
    return total - rate  # Mistake: subtracts rate as a fixed amount, not a percentage.


def display_receipt(total):
    return f"Total: ${total:.2f}"
