"""clockout of Clock. Written by codegen from the rows: do not edit."""


def span(start, finish):
    if type(start) not in (int,):
        raise ValueError
    if start < 0:
        raise ValueError
    if start > 1439:
        raise ValueError
    if type(finish) not in (int,):
        raise ValueError
    if finish < 0:
        raise ValueError
    if finish > 1439:
        raise ValueError
    if finish < start:
        result = finish - start + 1440
    else:
        result = finish - start
    return result
