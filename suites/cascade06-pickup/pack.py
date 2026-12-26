"""packout of Pack. Written by codegen from the rows: do not edit."""


def pieces(cartons):
    if type(cartons) not in (int,):
        raise ValueError
    if cartons < 1:
        raise ValueError
    if cartons > 8:
        raise ValueError
    return cartons * 6
