"""monoout of Mono. Written by codegen from the rows: do not edit."""


def mono(pages):
    if type(pages) not in (int,):
        raise ValueError
    if pages < 0:
        raise ValueError
    if pages > 200:
        raise ValueError
    return 8 * -(-pages // 2)
