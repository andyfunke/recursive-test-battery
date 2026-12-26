"""sampleout of Sample. Written by codegen from the rows: do not edit."""


def sample(base, extra):
    if type(base) not in (int,):
        raise ValueError
    if base < 0:
        raise ValueError
    if base > 200:
        raise ValueError
    if type(extra) not in (int,):
        raise ValueError
    if extra < 0:
        raise ValueError
    if extra > 200:
        raise ValueError
    return base + extra
