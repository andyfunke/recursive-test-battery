"""insetout of Inset. Written by codegen from the rows: do not edit."""


def inset(px):
    if type(px) not in (int,):
        raise ValueError
    if px < 1:
        raise ValueError
    if px > 160:
        raise ValueError
    return (160 - px) // 2
