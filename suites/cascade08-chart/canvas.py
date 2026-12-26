"""canvasout of Canvas. Written by codegen from the rows: do not edit."""


def top(pixels):
    if type(pixels) not in (int,):
        raise ValueError
    if pixels < 0:
        raise ValueError
    if pixels > 100:
        raise ValueError
    return 110 - pixels
