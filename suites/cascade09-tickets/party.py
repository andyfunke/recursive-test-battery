"""partyout of Party. Written by codegen from the rows: do not edit."""


def party(adults, minors):
    if type(adults) not in (int,):
        raise ValueError
    if adults < 1:
        raise ValueError
    if adults > 6:
        raise ValueError
    if type(minors) not in (int,):
        raise ValueError
    if minors < 0:
        raise ValueError
    if minors > 6:
        raise ValueError
    return adults + minors
