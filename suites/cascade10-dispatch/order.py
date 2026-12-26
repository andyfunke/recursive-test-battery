"""orderout of Order. Written by codegen from the rows: do not edit."""


def boxes(packed, loose):
    if type(packed) not in (int,):
        raise ValueError
    if packed < 0:
        raise ValueError
    if packed > 12:
        raise ValueError
    if type(loose) not in (int,):
        raise ValueError
    if loose < 0:
        raise ValueError
    if loose > 12:
        raise ValueError
    return packed + loose
