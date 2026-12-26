"""depotout of Depot. Written by codegen from the rows: do not edit."""

balance = 24


def send(count):
    global balance
    if type(count) not in (int,):
        raise ValueError
    if count < 0:
        raise ValueError
    if count > 24:
        raise ValueError
    if count > balance:
        raise PermissionError
    balance = balance - count
    return balance


def receive(count):
    global balance
    if type(count) not in (int,):
        raise ValueError
    if count < 1:
        raise ValueError
    if count > 24:
        raise ValueError
    if balance + count > 24:
        raise OverflowError
    balance = balance + count
    return balance


def remaining():
    return balance
