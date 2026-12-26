"""From the specification, by key@revision:
R04.1-Window cascade09-tickets:10042006000000000000@0811e3493c7bd5aadc9f7039cbdff249f7f005c9635851de16e10b78f5a4a475
R05.1-Window cascade09-tickets:10042007000000000000@2e690f63f4ed27f1869874dcb4e585aadeafdc599f55d665a0e7bcea22eece90
R06.1-Window cascade09-tickets:10042008000000000000@9f5eef61cea086b9ee80ef7ae7054cc581265421b630b115bbd6a2fbf13a077a
R07.1-Window cascade09-tickets:10042009000000000000@5d31b74e92df5c1f3844a457460a65efa63eb7e0be34af211b0f36240284bbb3
R08.1-Window cascade09-tickets:1004200a000000000000@d9ced1b414a214c6a72369b9609d8b801ff8b78b3c38acdf630da95363215709
R09.1-Window cascade09-tickets:1004200b000000000000@5d6d59077d6dc2e7a2090ea467b429a6885cbc870026620e9b380108532d41fc
R10.1-Window cascade09-tickets:1004200c000000000000@9b114add26faf8069556c997123148217c559b739649b72025a337748e0a26b3
R11.1-Window cascade09-tickets:1004200d000000000000@815953508e14e736d06be17604e61d5a50deff1e47e9b8ec74bda22d0a1dd898
R12.1-Window cascade09-tickets:1004200e000000000000@5951cf2d794d25f14023ca1831cf747613ec5ad6290cc177a0f95391de6b084e
R13.1-Window cascade09-tickets:1004200f000000000000@a7f34f60ea42075610db4b7175a949e9c5c8fad0f6abc0ad7e57a32093d45a63
R14.1-Window cascade09-tickets:10042010000000000000@a9a6147bc1f1706352653af4f927b2528a866f4e94af208c35087b4f45009955
"""
import unittest
import importlib
import window


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Window(unittest.TestCase):
    def setUp(self):
        importlib.reload(window)

    def test_01(self):
        """R04.1-Window, R13.1-Window: seats()"""
        self.assertEqual(seen(window.seats, ()), ('int', 12))

    def test_02(self):
        """R06.1-Window: sell('')"""
        self.assertEqual(seen(window.sell, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R06.1-Window: sell(0)"""
        self.assertEqual(seen(window.sell, (0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_04(self):
        """R06.1-Window: sell(1)"""
        self.assertEqual(seen(window.sell, (1,)), ('int', 1))

    def test_05(self):
        """R06.1-Window: sell(1.0)"""
        self.assertEqual(seen(window.sell, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_06(self):
        """R06.1-Window: sell(13)"""
        self.assertEqual(seen(window.sell, (13,), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R06.1-Window: sell(4)"""
        self.assertEqual(seen(window.sell, (4,)), ('int', 4))

    def test_08(self):
        """R06.1-Window: sell(5)"""
        self.assertEqual(seen(window.sell, (5,)), ('int', 5))

    def test_09(self):
        """R06.1-Window, R07.1-Window: sell(None)"""
        self.assertEqual(seen(window.sell, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R06.1-Window: sell([])"""
        self.assertEqual(seen(window.sell, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R06.1-Window: sell(b'5')"""
        self.assertEqual(seen(window.sell, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R05.1-Window, R10.1-Window: undo()"""
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))

    def test_13(self):
        """R04.1-Window, R13.1-Window: seats(), then seats()"""
        self.assertEqual(seen(window.seats, ()), ('int', 12))
        self.assertEqual(seen(window.seats, ()), ('int', 12))

    def test_14(self):
        """R04.1-Window, R10.1-Window: seats(), then undo()"""
        self.assertEqual(seen(window.seats, ()), ('int', 12))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))

    def test_15(self):
        """R06.1-Window, R10.1-Window: sell(1), then undo()"""
        self.assertEqual(seen(window.sell, (1,)), ('int', 1))
        self.assertEqual(seen(window.undo, ()), ('int', 12))

    def test_16(self):
        """R06.1-Window, R07.1-Window: sell(10), then sell(2)"""
        self.assertEqual(seen(window.sell, (10,)), ('int', 10))
        self.assertEqual(seen(window.sell, (2,)), ('int', 2))

    def test_17(self):
        """R06.1-Window, R07.1-Window: sell(10), then sell(3)"""
        self.assertEqual(seen(window.sell, (10,)), ('int', 10))
        self.assertEqual(seen(window.sell, (3,), 'PermissionError'), ('refuses', 'PermissionError'))

    def test_18(self):
        """R06.1-Window, R07.1-Window: sell(12), then sell(1)"""
        self.assertEqual(seen(window.sell, (12,)), ('int', 12))
        self.assertEqual(seen(window.sell, (1,), 'PermissionError'), ('refuses', 'PermissionError'))

    def test_19(self):
        """R07.1-Window: sell(2), then seats()"""
        self.assertEqual(seen(window.sell, (2,)), ('int', 2))
        self.assertEqual(seen(window.seats, ()), ('int', 10))

    def test_20(self):
        """R07.1-Window: sell(2), then sell(5)"""
        self.assertEqual(seen(window.sell, (2,)), ('int', 2))
        self.assertEqual(seen(window.sell, (5,)), ('int', 5))

    def test_21(self):
        """R08.1-Window, R11.1-Window: sell(2), then undo()"""
        self.assertEqual(seen(window.sell, (2,)), ('int', 2))
        self.assertEqual(seen(window.undo, ()), ('int', 12))

    def test_22(self):
        """R08.1-Window: sell(3), then seats()"""
        self.assertEqual(seen(window.sell, (3,)), ('int', 3))
        self.assertEqual(seen(window.seats, ()), ('int', 9))

    def test_23(self):
        """R08.1-Window: sell(4), then seats()"""
        self.assertEqual(seen(window.sell, (4,)), ('int', 4))
        self.assertEqual(seen(window.seats, ()), ('int', 8))

    def test_24(self):
        """R08.1-Window, R11.1-Window: sell(4), then undo()"""
        self.assertEqual(seen(window.sell, (4,)), ('int', 4))
        self.assertEqual(seen(window.undo, ()), ('int', 12))

    def test_25(self):
        """R08.1-Window: sell(5), then seats()"""
        self.assertEqual(seen(window.sell, (5,)), ('int', 5))
        self.assertEqual(seen(window.seats, ()), ('int', 7))

    def test_26(self):
        """R08.1-Window: sell(6), then seats()"""
        self.assertEqual(seen(window.sell, (6,)), ('int', 6))
        self.assertEqual(seen(window.seats, ()), ('int', 6))

    def test_27(self):
        """R08.1-Window, R11.1-Window: sell(1), then sell(2), then undo()"""
        self.assertEqual(seen(window.sell, (1,)), ('int', 1))
        self.assertEqual(seen(window.sell, (2,)), ('int', 2))
        self.assertEqual(seen(window.undo, ()), ('int', 11))

    def test_28(self):
        """R06.1-Window: sell(1), then sell(True), then undo()"""
        self.assertEqual(seen(window.sell, (1,)), ('int', 1))
        self.assertEqual(seen(window.sell, (True,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(window.undo, ()), ('int', 12))

    def test_29(self):
        """R08.1-Window, R10.1-Window, R11.1-Window: sell(1), then undo(), then undo()"""
        self.assertEqual(seen(window.sell, (1,)), ('int', 1))
        self.assertEqual(seen(window.undo, ()), ('int', 12))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))

    def test_30(self):
        """R09.1-Window: sell(2), then sell(3), then seats()"""
        self.assertEqual(seen(window.sell, (2,)), ('int', 2))
        self.assertEqual(seen(window.sell, (3,)), ('int', 3))
        self.assertEqual(seen(window.seats, ()), ('int', 7))

    def test_31(self):
        """R08.1-Window, R11.1-Window: sell(3), then undo(), then seats()"""
        self.assertEqual(seen(window.sell, (3,)), ('int', 3))
        self.assertEqual(seen(window.undo, ()), ('int', 12))
        self.assertEqual(seen(window.seats, ()), ('int', 12))

    def test_32(self):
        """R09.1-Window: sell(4), then seats(), then seats()"""
        self.assertEqual(seen(window.sell, (4,)), ('int', 4))
        self.assertEqual(seen(window.seats, ()), ('int', 8))
        self.assertEqual(seen(window.seats, ()), ('int', 8))

    def test_33(self):
        """R08.1-Window, R11.1-Window: sell(4), then undo(), then seats()"""
        self.assertEqual(seen(window.sell, (4,)), ('int', 4))
        self.assertEqual(seen(window.undo, ()), ('int', 12))
        self.assertEqual(seen(window.seats, ()), ('int', 12))

    def test_34(self):
        """R06.1-Window: sell([12]), then sell(5), then seats()"""
        self.assertEqual(seen(window.sell, ([12],), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(window.sell, (5,)), ('int', 5))
        self.assertEqual(seen(window.seats, ()), ('int', 7))

    def test_35(self):
        """R05.1-Window, R10.1-Window: undo(), then sell(3), then seats()"""
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))
        self.assertEqual(seen(window.sell, (3,)), ('int', 3))
        self.assertEqual(seen(window.seats, ()), ('int', 9))

    def test_36(self):
        """R06.1-Window: sell(-1), then sell(6), then sell({'a': 1}), then seats()"""
        self.assertEqual(seen(window.sell, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(window.sell, (6,)), ('int', 6))
        self.assertEqual(seen(window.sell, ({'a': 1},), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(window.seats, ()), ('int', 6))

    def test_37(self):
        """R06.1-Window, R07.1-Window: sell(1), then sell(12), then undo(), then undo()"""
        self.assertEqual(seen(window.sell, (1,)), ('int', 1))
        self.assertEqual(seen(window.sell, (12,), 'PermissionError'), ('refuses', 'PermissionError'))
        self.assertEqual(seen(window.undo, ()), ('int', 12))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))

    def test_38(self):
        """R08.1-Window, R11.1-Window: sell(1), then sell(3), then undo(), then seats()"""
        self.assertEqual(seen(window.sell, (1,)), ('int', 1))
        self.assertEqual(seen(window.sell, (3,)), ('int', 3))
        self.assertEqual(seen(window.undo, ()), ('int', 11))
        self.assertEqual(seen(window.seats, ()), ('int', 11))

    def test_39(self):
        """R10.1-Window, R12.1-Window: sell(2), then sell(3), then undo(), then seats()"""
        self.assertEqual(seen(window.sell, (2,)), ('int', 2))
        self.assertEqual(seen(window.sell, (3,)), ('int', 3))
        self.assertEqual(seen(window.undo, ()), ('int', 10))
        self.assertEqual(seen(window.seats, ()), ('int', 10))

    def test_40(self):
        """R11.1-Window, R12.1-Window: sell(2), then sell(4), then undo(), then seats()"""
        self.assertEqual(seen(window.sell, (2,)), ('int', 2))
        self.assertEqual(seen(window.sell, (4,)), ('int', 4))
        self.assertEqual(seen(window.undo, ()), ('int', 10))
        self.assertEqual(seen(window.seats, ()), ('int', 10))

    def test_41(self):
        """R05.1-Window, R06.1-Window: undo(), then sell(3), then sell(-1), then undo()"""
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))
        self.assertEqual(seen(window.sell, (3,)), ('int', 3))
        self.assertEqual(seen(window.sell, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(window.undo, ()), ('int', 12))

    def test_42(self):
        """R06.1-Window, R14.1-Window: sell(4), then seats(), then seats(), then undo(), then sell('12')"""
        self.assertEqual(seen(window.sell, (4,)), ('int', 4))
        self.assertEqual(seen(window.seats, ()), ('int', 8))
        self.assertEqual(seen(window.seats, ()), ('int', 8))
        self.assertEqual(seen(window.undo, ()), ('int', 12))
        self.assertEqual(seen(window.sell, ('12',), 'ValueError'), ('refuses', 'ValueError'))

    def test_43(self):
        """R06.1-Window, R11.1-Window, R14.1-Window: sell(6), then seats(), then undo(), then sell(23), then undo(), then sell(12), then sell(0)"""
        self.assertEqual(seen(window.sell, (6,)), ('int', 6))
        self.assertEqual(seen(window.seats, ()), ('int', 6))
        self.assertEqual(seen(window.undo, ()), ('int', 12))
        self.assertEqual(seen(window.sell, (23,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))
        self.assertEqual(seen(window.sell, (12,)), ('int', 12))
        self.assertEqual(seen(window.sell, (0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_44(self):
        """R06.1-Window, R10.1-Window: seats(), then undo(), then undo(), then sell(6.5), then seats(), then undo(), then undo(), then undo()"""
        self.assertEqual(seen(window.seats, ()), ('int', 12))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))
        self.assertEqual(seen(window.sell, (6.5,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(window.seats, ()), ('int', 12))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))

    def test_45(self):
        """R06.1-Window: sell(13), then sell(7), then sell(13), then undo(), then undo(), then undo(), then seats(), then seats()"""
        self.assertEqual(seen(window.sell, (13,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(window.sell, (7,)), ('int', 7))
        self.assertEqual(seen(window.sell, (13,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(window.undo, ()), ('int', 12))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))
        self.assertEqual(seen(window.seats, ()), ('int', 12))
        self.assertEqual(seen(window.seats, ()), ('int', 12))

    def test_46(self):
        """R07.1-Window: undo(), then undo(), then seats(), then sell(2), then sell(2), then seats(), then seats(), then sell(10)"""
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'))
        self.assertEqual(seen(window.seats, ()), ('int', 12))
        self.assertEqual(seen(window.sell, (2,)), ('int', 2))
        self.assertEqual(seen(window.sell, (2,)), ('int', 2))
        self.assertEqual(seen(window.seats, ()), ('int', 8))
        self.assertEqual(seen(window.seats, ()), ('int', 8))
        self.assertEqual(seen(window.sell, (10,), 'PermissionError'), ('refuses', 'PermissionError'))
