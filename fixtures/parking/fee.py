"""cents of Fee. Written by codegen from the rows: do not edit."""


def fee_cents(minutes):
    if type(minutes) not in (int,):
        raise ValueError
    if minutes < 0:
        raise ValueError
    charge = 150 * -(-minutes // 30)
    return min(charge, 2000)
