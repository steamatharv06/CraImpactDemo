from math_utils import add, divide


def compute_total(prices):
    total = 0
    for price in prices:
        total = add(total, price)
    return total


def average(prices):
    # Breaks if divide() changes or if prices is empty
    total = compute_total(prices)
    return divide(total, len(prices))
