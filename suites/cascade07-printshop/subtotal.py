"""subtotalout of Subtotal. Written by codegen from the rows: do not edit."""


def combine(black, rgb):
    if type(black) not in (int,):
        raise ValueError
    if black < 0:
        raise ValueError
    if black > 800:
        raise ValueError
    if type(rgb) not in (int,):
        raise ValueError
    if rgb < 0:
        raise ValueError
    if rgb > 6000:
        raise ValueError
    return black + rgb
