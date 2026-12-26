"""minutes of Duration. Written by codegen from the rows: do not edit."""


def billable_minutes(entry, exit):
    if type(entry) not in (int,):
        raise ValueError
    if entry < 0:
        raise ValueError
    if entry > 1439:
        raise ValueError
    if type(exit) not in (int,):
        raise ValueError
    if exit < 0:
        raise ValueError
    if exit > 1439:
        raise ValueError
    if exit > entry:
        elapsed = exit - entry
    elif exit < entry:
        elapsed = exit - entry + 1440
    else:
        elapsed = 0
    if elapsed <= 10:
        result = 0
    else:
        result = elapsed
    return result
