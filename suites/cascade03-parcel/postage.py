"""postageout of Postage. Written by codegen from the rows: do not edit."""


def postage(kg):
    if type(kg) not in (int,):
        raise ValueError
    if kg < 1:
        raise ValueError
    if kg > 20:
        raise ValueError
    return 300 + 75 * kg
