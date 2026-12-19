def calculate_total(prices):
    amount = 0
    for item in prices:
        amount += item
    return amount


def apply_discount(total, rate):
    return total * (1 - rate)


def display_receipt(total):
    return 'Total: $' + str(total)  # Mistake: no two-decimal formatting.
