"""palletout of Pallet. Written by codegen from the rows: do not edit."""


def places(left):
    if type(left) not in (int,):
        raise ValueError
    if left < 0:
        raise ValueError
    if left > 24:
        raise ValueError
    return -(-left // 4)
