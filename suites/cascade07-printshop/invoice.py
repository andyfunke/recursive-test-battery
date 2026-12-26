"""invoiceout of Invoice. Written by codegen from the rows: do not edit."""


def due(subtotal):
    if type(subtotal) not in (int,):
        raise ValueError
    if subtotal < 0:
        raise ValueError
    if subtotal > 6800:
        raise ValueError
    if subtotal == 0:
        result = 0
    else:
        result = subtotal + 25
    return result
