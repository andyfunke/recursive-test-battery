"""zoomout of Zoom. Written by codegen from the rows: do not edit."""


def pitch(mode):
    if type(mode) not in (int,):
        raise ValueError
    if mode < 0:
        raise ValueError
    if mode > 1:
        raise ValueError
    return 10 + mode * 10
