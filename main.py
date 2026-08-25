from api import average, compute_total


def run():
    prices = [10, 20, 30]
    print("total", compute_total(prices))
    print("avg", average(prices))


if __name__ == "__main__":
    run()
