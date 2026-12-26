"""edgeout of Edge. Written by codegen from the rows: do not edit."""


def right(left, size):
    if type(left) not in (int,):
        raise ValueError
    if left < 0:
        raise ValueError
    if left > 79:
        raise ValueError
    if type(size) not in (int,):
        raise ValueError
    if size < 1:
        raise ValueError
    if size > 160:
        raise ValueError
    return left + size
