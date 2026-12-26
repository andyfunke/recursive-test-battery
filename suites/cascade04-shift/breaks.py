"""breaksout of Breaks. Written by codegen from the rows: do not edit."""


def net(duration, rest):
    if type(duration) not in (int,):
        raise ValueError
    if duration < 0:
        raise ValueError
    if duration > 1439:
        raise ValueError
    if type(rest) not in (int,):
        raise ValueError
    if rest < 0:
        raise ValueError
    if rest > 1439:
        raise ValueError
    if rest > duration:
        raise ValueError
    return duration - rest
