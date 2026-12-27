from prices import subtotal
from delivery import estimate


def quote(lines, region):
    return subtotal(lines) + estimate(region)


if __name__ == "__main__":
    print(quote([(1250, 2), (400, 1)], "local"))
