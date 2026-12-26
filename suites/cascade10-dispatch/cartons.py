"""cartonsout of Cartons. Written by codegen from the rows: do not edit."""


def cartons(units):
    if type(units) not in (int,):
        raise ValueError
    if units < 0:
        raise ValueError
    if units > 120:
        raise ValueError
    return -(-units // 10)
