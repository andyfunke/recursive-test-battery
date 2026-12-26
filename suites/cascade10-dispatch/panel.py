"""panelout of Panel. Written by codegen from the rows: do not edit."""


def pixels(slots, step):
    if type(slots) not in (int,):
        raise ValueError
    if slots < 0:
        raise ValueError
    if slots > 6:
        raise ValueError
    if type(step) not in (int,):
        raise ValueError
    if step < 10:
        raise ValueError
    if step > 20:
        raise ValueError
    return slots * step
