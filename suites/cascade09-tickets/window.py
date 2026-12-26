"""windowout of Window. Written by codegen from the rows: do not edit."""

free = 12
last = 0


def sell(size):
    global free, last
    if type(size) not in (int,):
        raise ValueError
    if size < 1:
        raise ValueError
    if size > 12:
        raise ValueError
    if size > free:
        raise PermissionError
    free = free - size
    last = size
    return size


def undo():
    global free, last
    if last == 0:
        raise LookupError
    free = free + last
    last = 0
    return free


def seats():
    return free
