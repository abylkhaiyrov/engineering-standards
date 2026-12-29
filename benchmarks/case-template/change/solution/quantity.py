import re


class InvalidQuantity(ValueError):
    pass


def parse_quantity(text):
    if not isinstance(text, str) or not re.fullmatch(r"[1-9][0-9]?", text):
        raise InvalidQuantity(text)
    return int(text)
