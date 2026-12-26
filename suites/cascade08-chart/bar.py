"""barout of Bar. Written by codegen from the rows: do not edit."""


def height(total, peak):
    if type(total) not in (int,):
        raise ValueError
    if total < 0:
        raise ValueError
    if total > 400:
        raise ValueError
    if type(peak) not in (int,):
        raise ValueError
    if peak < 100:
        raise ValueError
    if peak > 200:
        raise ValueError
    return min(100, 100 * total // peak)
