"""colourout of Colour. Written by codegen from the rows: do not edit."""


def colour(count):
    if type(count) not in (int,):
        raise ValueError
    if count < 0:
        raise ValueError
    if count > 200:
        raise ValueError
    return 30 * count
