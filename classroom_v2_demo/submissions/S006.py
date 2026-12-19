def calculate_total(prices):
    if not prices:
        return 0
    return sum(prices)


def apply_discount(total, rate):
    if not 0 <= rate <= 1:
        raise ValueError("Discount rate must be between 0 and 1")
    return round(total * (1 - rate), 2)


def display_receipt(total):
    return f"Total: ${total:.2f}"
