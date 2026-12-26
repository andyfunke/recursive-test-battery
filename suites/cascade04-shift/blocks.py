"""blocksout of Blocks. Written by codegen from the rows: do not edit."""


def quarters(worked):
    if type(worked) not in (int,):
        raise ValueError
    if worked < 0:
        raise ValueError
    if worked > 1439:
        raise ValueError
    return -(-worked // 15)
