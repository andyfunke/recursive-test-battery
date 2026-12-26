"""fitout of Fit. Written by codegen from the rows: do not edit."""


def fit(width):
    if type(width) not in (int,):
        raise ValueError
    if width < 1:
        raise ValueError
    if width > 4096:
        raise ValueError
    return min(width, 160)
