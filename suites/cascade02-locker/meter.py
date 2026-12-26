"""meterout of Meter. Written by codegen from the rows: do not edit."""


def metered(minutes):
    if type(minutes) not in (int,):
        raise ValueError
    if minutes < 0:
        raise ValueError
    if minutes > 1440:
        raise ValueError
    return max(0, minutes - 15)
