"""scaleout of Scale. Written by codegen from the rows: do not edit."""


def scale(view):
    if type(view) not in (int,):
        raise ValueError
    if view < 0:
        raise ValueError
    if view > 1:
        raise ValueError
    return 100 + 100 * view
