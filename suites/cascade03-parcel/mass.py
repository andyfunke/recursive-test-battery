"""massout of Mass. Written by codegen from the rows: do not edit."""


def heavier(measured, dimensional):
    if type(measured) not in (int,):
        raise ValueError
    if measured < 1:
        raise ValueError
    if measured > 20:
        raise ValueError
    if type(dimensional) not in (int,):
        raise ValueError
    if dimensional < 0:
        raise ValueError
    if dimensional > 10:
        raise ValueError
    return max(measured, dimensional)
