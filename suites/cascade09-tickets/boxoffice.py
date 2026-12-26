"""boxofficeout of Boxoffice. Written by codegen from the rows: do not edit."""


def price(sold):
    if type(sold) not in (int,):
        raise ValueError
    if sold < 1:
        raise ValueError
    if sold > 12:
        raise ValueError
    return sold * 800
