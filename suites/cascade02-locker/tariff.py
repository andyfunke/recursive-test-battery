"""tariffout of Tariff. Written by codegen from the rows: do not edit."""


def charge(elapsed):
    if type(elapsed) not in (int,):
        raise ValueError
    if elapsed < 0:
        raise ValueError
    if elapsed > 1440:
        raise ValueError
    raw = 120 * -(-elapsed // 60)
    return min(raw, 550)
