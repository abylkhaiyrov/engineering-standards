class InvalidQuantity(ValueError):
    pass


def parse_quantity(text):
    return int(text)
