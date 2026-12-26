"""shelfout of Shelf. Written by codegen from the rows: do not edit."""

stock = 48


def reserve(qty):
    global stock
    if type(qty) not in (int,):
        raise ValueError
    if qty < 1:
        raise ValueError
    if qty > 48:
        raise ValueError
    if qty > stock:
        raise PermissionError
    stock = stock - qty
    return stock


def release(qty):
    global stock
    if type(qty) not in (int,):
        raise ValueError
    if qty < 1:
        raise ValueError
    if qty > 48:
        raise ValueError
    if stock + qty > 48:
        raise OverflowError
    stock = stock + qty
    return stock


def available():
    return stock
