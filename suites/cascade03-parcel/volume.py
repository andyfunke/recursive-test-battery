"""volumeout of Volume. Written by codegen from the rows: do not edit."""


def bulk(cc):
    if type(cc) not in (int,):
        raise ValueError
    if cc < 0:
        raise ValueError
    if cc > 50000:
        raise ValueError
    return -(-cc // 5000)
