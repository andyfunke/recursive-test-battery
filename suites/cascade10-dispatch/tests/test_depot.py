"""From the specification, by key@revision:
R06.1-Depot cascade10-dispatch:10042008000000000000@ed9cd398c3157e66bc689e04090e320d3e1c97d6813dd9605ea5f62fdee4893d
R07.1-Depot cascade10-dispatch:10042009000000000000@546e1fff0da209f56f6a4d72da300af41189736271dc21a85fd2d750a3b4c649
R08.1-Depot cascade10-dispatch:1004200a000000000000@2577c755aa4852c7440724a9f0c82e4e2be707f1364189ff4a7cce91d51f4740
R09.1-Depot cascade10-dispatch:1004200b000000000000@20e7e8be407132880756a6d1b6bf9ce8836de29c33dcc438ec9c59c7f8ac6637
R10.1-Depot cascade10-dispatch:1004200c000000000000@5ff8e6f217b549856c274a48d333963a1b4f3125d1b912fe22c57be4175cc687
R11.1-Depot cascade10-dispatch:1004200d000000000000@afbd64288a2a3d1ddc616cf03e76ad69d1dddaff0e317db9b5a06df9ab4fa3a3
R12.1-Depot cascade10-dispatch:1004200e000000000000@aa2f21ac71705d35c42247233706549126e0b5f2bb6120dce569742396a4c1d4
R13.1-Depot cascade10-dispatch:1004200f000000000000@f8acc155e63e49d2ec1cbd587aee3e4051969bb864799b986f8071c4d7897cb2
R14.1-Depot cascade10-dispatch:10042010000000000000@bb93edab2f71f3acb2a50184f211cbe3b54b62a03ccd608b11d67ec4290f7c40
R15.1-Depot cascade10-dispatch:10042011000000000000@9219a4391e1784abe773113368b890e07d34c1019e0c80f0a8717f265dedcc49
R16.1-Depot cascade10-dispatch:10042012000000000000@f2d55008bf474c1b82aa176f0088bab02134eb4fca911a558d16031eb6e2d0ca
"""
import unittest
import importlib
import depot


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Depot(unittest.TestCase):
    def setUp(self):
        importlib.reload(depot)

    def test_01(self):
        """R11.1-Depot: receive('')"""
        self.assertEqual(seen(depot.receive, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_02(self):
        """R11.1-Depot: receive(0)"""
        self.assertEqual(seen(depot.receive, (0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R06.1-Depot, R11.1-Depot, R12.1-Depot: receive(1)"""
        self.assertEqual(seen(depot.receive, (1,), 'OverflowError'), ('refuses', 'OverflowError'))

    def test_04(self):
        """R11.1-Depot: receive(25)"""
        self.assertEqual(seen(depot.receive, (25,), 'ValueError'), ('refuses', 'ValueError'))

    def test_05(self):
        """R11.1-Depot: receive(None)"""
        self.assertEqual(seen(depot.receive, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_06(self):
        """R11.1-Depot, R12.1-Depot: receive(b'5')"""
        self.assertEqual(seen(depot.receive, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R06.1-Depot, R15.1-Depot: remaining()"""
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))

    def test_08(self):
        """R07.1-Depot: send('')"""
        self.assertEqual(seen(depot.send, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R07.1-Depot: send(-1)"""
        self.assertEqual(seen(depot.send, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R06.1-Depot: send(0)"""
        self.assertEqual(seen(depot.send, (0,)), ('int', 24))

    def test_11(self):
        """R07.1-Depot: send(2)"""
        self.assertEqual(seen(depot.send, (2,)), ('int', 22))

    def test_12(self):
        """R07.1-Depot: send(25)"""
        self.assertEqual(seen(depot.send, (25,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R07.1-Depot: send(3)"""
        self.assertEqual(seen(depot.send, (3,)), ('int', 21))

    def test_14(self):
        """R07.1-Depot: send(None)"""
        self.assertEqual(seen(depot.send, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R07.1-Depot, R08.1-Depot: send([])"""
        self.assertEqual(seen(depot.send, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R07.1-Depot: send(b'5')"""
        self.assertEqual(seen(depot.send, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R07.1-Depot: send(0), then remaining()"""
        self.assertEqual(seen(depot.send, (0,)), ('int', 24))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))

    def test_18(self):
        """R07.1-Depot, R11.1-Depot, R13.1-Depot: send(1), then receive(1)"""
        self.assertEqual(seen(depot.send, (1,)), ('int', 23))
        self.assertEqual(seen(depot.receive, (1,)), ('int', 24))

    def test_19(self):
        """R07.1-Depot, R11.1-Depot, R12.1-Depot: send(1), then receive(2)"""
        self.assertEqual(seen(depot.send, (1,)), ('int', 23))
        self.assertEqual(seen(depot.receive, (2,), 'OverflowError'), ('refuses', 'OverflowError'))

    def test_20(self):
        """R07.1-Depot: send(1), then remaining()"""
        self.assertEqual(seen(depot.send, (1,)), ('int', 23))
        self.assertEqual(seen(depot.remaining, ()), ('int', 23))

    def test_21(self):
        """R07.1-Depot: send(1), then send(2.5)"""
        self.assertEqual(seen(depot.send, (1,)), ('int', 23))
        self.assertEqual(seen(depot.send, (2.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R08.1-Depot: send(2), then remaining()"""
        self.assertEqual(seen(depot.send, (2,)), ('int', 22))
        self.assertEqual(seen(depot.remaining, ()), ('int', 22))

    def test_23(self):
        """R08.1-Depot: send(20), then send(4)"""
        self.assertEqual(seen(depot.send, (20,)), ('int', 4))
        self.assertEqual(seen(depot.send, (4,)), ('int', 0))

    def test_24(self):
        """R08.1-Depot: send(20), then send(5)"""
        self.assertEqual(seen(depot.send, (20,)), ('int', 4))
        self.assertEqual(seen(depot.send, (5,), 'PermissionError'), ('refuses', 'PermissionError'))

    def test_25(self):
        """R07.1-Depot, R08.1-Depot: send(24), then send(1)"""
        self.assertEqual(seen(depot.send, (24,)), ('int', 0))
        self.assertEqual(seen(depot.send, (1,), 'PermissionError'), ('refuses', 'PermissionError'))

    def test_26(self):
        """R07.1-Depot: send(3), then send(0)"""
        self.assertEqual(seen(depot.send, (3,)), ('int', 21))
        self.assertEqual(seen(depot.send, (0,)), ('int', 21))

    def test_27(self):
        """R08.1-Depot, R12.1-Depot, R13.1-Depot: send(5), then receive(1)"""
        self.assertEqual(seen(depot.send, (5,)), ('int', 19))
        self.assertEqual(seen(depot.receive, (1,)), ('int', 20))

    def test_28(self):
        """R09.1-Depot, R12.1-Depot, R14.1-Depot: send(5), then receive(2)"""
        self.assertEqual(seen(depot.send, (5,)), ('int', 19))
        self.assertEqual(seen(depot.receive, (2,)), ('int', 21))

    def test_29(self):
        """R09.1-Depot: send(5), then remaining()"""
        self.assertEqual(seen(depot.send, (5,)), ('int', 19))
        self.assertEqual(seen(depot.remaining, ()), ('int', 19))

    def test_30(self):
        """R09.1-Depot, R13.1-Depot, R14.1-Depot: send(6), then receive(2)"""
        self.assertEqual(seen(depot.send, (6,)), ('int', 18))
        self.assertEqual(seen(depot.receive, (2,)), ('int', 20))

    def test_31(self):
        """R09.1-Depot: send(6), then remaining()"""
        self.assertEqual(seen(depot.send, (6,)), ('int', 18))
        self.assertEqual(seen(depot.remaining, ()), ('int', 18))

    def test_32(self):
        """R07.1-Depot, R12.1-Depot: receive(1), then send(25), then send(1.0)"""
        self.assertEqual(seen(depot.receive, (1,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(depot.send, (25,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.send, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_33(self):
        """R09.1-Depot, R12.1-Depot: receive(2), then send(6), then remaining()"""
        self.assertEqual(seen(depot.receive, (2,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(depot.send, (6,)), ('int', 18))
        self.assertEqual(seen(depot.remaining, ()), ('int', 18))

    def test_34(self):
        """R09.1-Depot, R11.1-Depot: receive(True), then remaining(), then send(2)"""
        self.assertEqual(seen(depot.receive, (True,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.send, (2,)), ('int', 22))

    def test_35(self):
        """R07.1-Depot, R11.1-Depot: remaining(), then send(25), then receive(24)"""
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.send, (25,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.receive, (24,), 'OverflowError'), ('refuses', 'OverflowError'))

    def test_36(self):
        """R09.1-Depot, R12.1-Depot: send(1), then receive(1), then receive(1)"""
        self.assertEqual(seen(depot.send, (1,)), ('int', 23))
        self.assertEqual(seen(depot.receive, (1,)), ('int', 24))
        self.assertEqual(seen(depot.receive, (1,), 'OverflowError'), ('refuses', 'OverflowError'))

    def test_37(self):
        """R09.1-Depot, R12.1-Depot, R16.1-Depot: send(2), then receive(2), then remaining()"""
        self.assertEqual(seen(depot.send, (2,)), ('int', 22))
        self.assertEqual(seen(depot.receive, (2,)), ('int', 24))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))

    def test_38(self):
        """R10.1-Depot: send(3), then send(2), then remaining()"""
        self.assertEqual(seen(depot.send, (3,)), ('int', 21))
        self.assertEqual(seen(depot.send, (2,)), ('int', 19))
        self.assertEqual(seen(depot.remaining, ()), ('int', 19))

    def test_39(self):
        """R10.1-Depot, R13.1-Depot: send(5), then receive(2), then remaining()"""
        self.assertEqual(seen(depot.send, (5,)), ('int', 19))
        self.assertEqual(seen(depot.receive, (2,)), ('int', 21))
        self.assertEqual(seen(depot.remaining, ()), ('int', 21))

    def test_40(self):
        """R11.1-Depot, R13.1-Depot: send(6), then receive(2), then remaining()"""
        self.assertEqual(seen(depot.send, (6,)), ('int', 18))
        self.assertEqual(seen(depot.receive, (2,)), ('int', 20))
        self.assertEqual(seen(depot.remaining, ()), ('int', 20))

    def test_41(self):
        """R11.1-Depot, R13.1-Depot: send(6), then receive(3), then remaining()"""
        self.assertEqual(seen(depot.send, (6,)), ('int', 18))
        self.assertEqual(seen(depot.receive, (3,)), ('int', 21))
        self.assertEqual(seen(depot.remaining, ()), ('int', 21))

    def test_42(self):
        """R11.1-Depot, R13.1-Depot: send(7), then receive(3), then remaining()"""
        self.assertEqual(seen(depot.send, (7,)), ('int', 17))
        self.assertEqual(seen(depot.receive, (3,)), ('int', 20))
        self.assertEqual(seen(depot.remaining, ()), ('int', 20))

    def test_43(self):
        """R07.1-Depot: send([24]), then send(5), then remaining()"""
        self.assertEqual(seen(depot.send, ([24],), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.send, (5,)), ('int', 19))
        self.assertEqual(seen(depot.remaining, ()), ('int', 19))

    def test_44(self):
        """R07.1-Depot, R11.1-Depot: send(31), then receive(22), then receive([]), then send(50), then receive(21)"""
        self.assertEqual(seen(depot.send, (31,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.receive, (22,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(depot.receive, ([],), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.send, (50,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.receive, (21,), 'OverflowError'), ('refuses', 'OverflowError'))

    def test_45(self):
        """R07.1-Depot, R11.1-Depot: send({'a': 12}), then receive(23), then send(2), then receive({'a': 24}), then send(25)"""
        self.assertEqual(seen(depot.send, ({'a': 12},), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.receive, (23,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(depot.send, (2,)), ('int', 22))
        self.assertEqual(seen(depot.receive, ({'a': 24},), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.send, (25,), 'ValueError'), ('refuses', 'ValueError'))

    def test_46(self):
        """R07.1-Depot, R16.1-Depot: send(-1), then send(5), then receive(2), then send(24), then send(24), then send(6)"""
        self.assertEqual(seen(depot.send, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.send, (5,)), ('int', 19))
        self.assertEqual(seen(depot.receive, (2,)), ('int', 21))
        self.assertEqual(seen(depot.send, (24,), 'PermissionError'), ('refuses', 'PermissionError'))
        self.assertEqual(seen(depot.send, (24,), 'PermissionError'), ('refuses', 'PermissionError'))
        self.assertEqual(seen(depot.send, (6,)), ('int', 15))

    def test_47(self):
        """R11.1-Depot: receive('25'), then receive(12), then receive(2), then remaining(), then send(0), then remaining(), then receive(33)"""
        self.assertEqual(seen(depot.receive, ('25',), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.receive, (12,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(depot.receive, (2,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.send, (0,)), ('int', 24))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.receive, (33,), 'ValueError'), ('refuses', 'ValueError'))

    def test_48(self):
        """R07.1-Depot, R11.1-Depot: receive(2), then receive(25), then remaining(), then receive(26), then send(False), then receive(25), then remaining()"""
        self.assertEqual(seen(depot.receive, (2,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(depot.receive, (25,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.receive, (26,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.send, (False,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.receive, (25,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))

    def test_49(self):
        """R07.1-Depot, R11.1-Depot, R12.1-Depot: receive(5), then send(25), then receive(2.0), then remaining(), then receive(23), then remaining(), then remaining()"""
        self.assertEqual(seen(depot.receive, (5,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(depot.send, (25,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.receive, (2.0,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.receive, (23,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))

    def test_50(self):
        """R11.1-Depot: remaining(), then remaining(), then remaining(), then send(2), then receive([1]), then remaining(), then send(12)"""
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.send, (2,)), ('int', 22))
        self.assertEqual(seen(depot.receive, ([1],), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.remaining, ()), ('int', 22))
        self.assertEqual(seen(depot.send, (12,)), ('int', 10))

    def test_51(self):
        """R15.1-Depot: remaining(), then send(1), then send(0), then remaining(), then send(17), then remaining(), then send(0)"""
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.send, (1,)), ('int', 23))
        self.assertEqual(seen(depot.send, (0,)), ('int', 23))
        self.assertEqual(seen(depot.remaining, ()), ('int', 23))
        self.assertEqual(seen(depot.send, (17,)), ('int', 6))
        self.assertEqual(seen(depot.remaining, ()), ('int', 6))
        self.assertEqual(seen(depot.send, (0,)), ('int', 6))

    def test_52(self):
        """R07.1-Depot, R08.1-Depot, R11.1-Depot: send(12), then remaining(), then receive(12.5), then send(24), then send(0), then remaining(), then remaining()"""
        self.assertEqual(seen(depot.send, (12,)), ('int', 12))
        self.assertEqual(seen(depot.remaining, ()), ('int', 12))
        self.assertEqual(seen(depot.receive, (12.5,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.send, (24,), 'PermissionError'), ('refuses', 'PermissionError'))
        self.assertEqual(seen(depot.send, (0,)), ('int', 12))
        self.assertEqual(seen(depot.remaining, ()), ('int', 12))
        self.assertEqual(seen(depot.remaining, ()), ('int', 12))

    def test_53(self):
        """R07.1-Depot, R11.1-Depot: receive(5), then receive(-1), then receive(25), then remaining(), then remaining(), then send(1), then receive(23), then send('2')"""
        self.assertEqual(seen(depot.receive, (5,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(depot.receive, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.receive, (25,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.remaining, ()), ('int', 24))
        self.assertEqual(seen(depot.send, (1,)), ('int', 23))
        self.assertEqual(seen(depot.receive, (23,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(depot.send, ('2',), 'ValueError'), ('refuses', 'ValueError'))
