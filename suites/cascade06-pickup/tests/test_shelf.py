"""From the specification, by key@revision:
R03.1-Shelf cascade06-pickup:10042005000000000000@95c93becf4aae74a221436360524c42f1f6645f326bf79b0731625d19073819c
R04.1-Shelf cascade06-pickup:10042006000000000000@60bbfc288e1ebc5fbdd40c983f29a7e36ed2d2aac4f293229afcf5b339cf48c0
R05.1-Shelf cascade06-pickup:10042007000000000000@e34004a635aab73023d57f7e09f1beb6ed6969cea061ff1b7540324094a58dbb
R06.1-Shelf cascade06-pickup:10042008000000000000@ad1fc4c556107242b514d74dff5df63920d4ffb69f23d4346c53f4b1d68fb280
R07.1-Shelf cascade06-pickup:10042009000000000000@c8b72f2267beab6ad0fd8ee06d8e7740024101a86702ce34e3b6aa304d7f55aa
R08.1-Shelf cascade06-pickup:1004200a000000000000@6c8469915258c5d491bbc7ba922ce0fa55d12b4fe7d2aa2310318e2a169b5b30
R09.1-Shelf cascade06-pickup:1004200b000000000000@1e3168d8ec775e2e3d1246a822244eb8fd5d5631c38446f64163b415ba81df77
R10.1-Shelf cascade06-pickup:1004200c000000000000@d9c9c5a5322be4c02531127a797211766bda54b726cd45e2618453ef2d69dc2e
R11.1-Shelf cascade06-pickup:1004200d000000000000@5093c0a8b627da4b6592c1df3259ba50e3fb150d21f4971433ed02adde6e9745
R12.1-Shelf cascade06-pickup:1004200e000000000000@97cbcc97282543c5c15777169e88657c1a34ece1aa8f5f3121a1c41ad273c505
R13.1-Shelf cascade06-pickup:1004200f000000000000@02566034a3be560a8003ed379f87d557e92afba70a859b4a6e36ff159ebda514
"""
import unittest
import importlib
import shelf


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Shelf(unittest.TestCase):
    def setUp(self):
        importlib.reload(shelf)

    def test_01(self):
        """R03.1-Shelf: available()"""
        self.assertEqual(seen(shelf.available, ()), ('int', 48))

    def test_02(self):
        """R08.1-Shelf: release('')"""
        self.assertEqual(seen(shelf.release, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R08.1-Shelf: release(0)"""
        self.assertEqual(seen(shelf.release, (0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_04(self):
        """R03.1-Shelf, R08.1-Shelf, R09.1-Shelf: release(1)"""
        self.assertEqual(seen(shelf.release, (1,), 'OverflowError'), ('refuses', 'OverflowError'))

    def test_05(self):
        """R08.1-Shelf: release(49)"""
        self.assertEqual(seen(shelf.release, (49,), 'ValueError'), ('refuses', 'ValueError'))

    def test_06(self):
        """R08.1-Shelf: release(None)"""
        self.assertEqual(seen(shelf.release, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R08.1-Shelf, R09.1-Shelf: release(b'5')"""
        self.assertEqual(seen(shelf.release, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R04.1-Shelf: reserve('')"""
        self.assertEqual(seen(shelf.reserve, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R04.1-Shelf: reserve(0)"""
        self.assertEqual(seen(shelf.reserve, (0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R03.1-Shelf: reserve(1)"""
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 47))

    def test_11(self):
        """R04.1-Shelf: reserve(4)"""
        self.assertEqual(seen(shelf.reserve, (4,)), ('int', 44))

    def test_12(self):
        """R04.1-Shelf: reserve(49)"""
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R04.1-Shelf: reserve(5)"""
        self.assertEqual(seen(shelf.reserve, (5,)), ('int', 43))

    def test_14(self):
        """R04.1-Shelf: reserve(None)"""
        self.assertEqual(seen(shelf.reserve, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R04.1-Shelf: reserve(True)"""
        self.assertEqual(seen(shelf.reserve, (True,), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R04.1-Shelf, R05.1-Shelf: reserve([])"""
        self.assertEqual(seen(shelf.reserve, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R04.1-Shelf: reserve(b'5')"""
        self.assertEqual(seen(shelf.reserve, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R12.1-Shelf: available(), then available()"""
        self.assertEqual(seen(shelf.available, ()), ('int', 48))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))

    def test_19(self):
        """R04.1-Shelf: reserve(1), then available()"""
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 47))
        self.assertEqual(seen(shelf.available, ()), ('int', 47))

    def test_20(self):
        """R04.1-Shelf, R08.1-Shelf, R10.1-Shelf: reserve(1), then release(1)"""
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 47))
        self.assertEqual(seen(shelf.release, (1,)), ('int', 48))

    def test_21(self):
        """R04.1-Shelf, R08.1-Shelf, R09.1-Shelf: reserve(1), then release(2)"""
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 47))
        self.assertEqual(seen(shelf.release, (2,), 'OverflowError'), ('refuses', 'OverflowError'))

    def test_22(self):
        """R04.1-Shelf: reserve(1), then reserve(4)"""
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 47))
        self.assertEqual(seen(shelf.reserve, (4,)), ('int', 43))

    def test_23(self):
        """R04.1-Shelf: reserve(11), then available()"""
        self.assertEqual(seen(shelf.reserve, (11,)), ('int', 37))
        self.assertEqual(seen(shelf.available, ()), ('int', 37))

    def test_24(self):
        """R05.1-Shelf: reserve(12), then available()"""
        self.assertEqual(seen(shelf.reserve, (12,)), ('int', 36))
        self.assertEqual(seen(shelf.available, ()), ('int', 36))

    def test_25(self):
        """R05.1-Shelf: reserve(2), then available()"""
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 46))
        self.assertEqual(seen(shelf.available, ()), ('int', 46))

    def test_26(self):
        """R06.1-Shelf, R09.1-Shelf, R11.1-Shelf: reserve(2), then release(1)"""
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 46))
        self.assertEqual(seen(shelf.release, (1,)), ('int', 47))

    def test_27(self):
        """R05.1-Shelf: reserve(42), then reserve(6)"""
        self.assertEqual(seen(shelf.reserve, (42,)), ('int', 6))
        self.assertEqual(seen(shelf.reserve, (6,)), ('int', 0))

    def test_28(self):
        """R05.1-Shelf: reserve(42), then reserve(7)"""
        self.assertEqual(seen(shelf.reserve, (42,)), ('int', 6))
        self.assertEqual(seen(shelf.reserve, (7,), 'PermissionError'), ('refuses', 'PermissionError'))

    def test_29(self):
        """R04.1-Shelf, R05.1-Shelf: reserve(48), then reserve(1)"""
        self.assertEqual(seen(shelf.reserve, (48,)), ('int', 0))
        self.assertEqual(seen(shelf.reserve, (1,), 'PermissionError'), ('refuses', 'PermissionError'))

    def test_30(self):
        """R06.1-Shelf, R09.1-Shelf, R11.1-Shelf: reserve(5), then release(3)"""
        self.assertEqual(seen(shelf.reserve, (5,)), ('int', 43))
        self.assertEqual(seen(shelf.release, (3,)), ('int', 46))

    def test_31(self):
        """R06.1-Shelf, R10.1-Shelf, R13.1-Shelf: reserve(5), then release(4)"""
        self.assertEqual(seen(shelf.reserve, (5,)), ('int', 43))
        self.assertEqual(seen(shelf.release, (4,)), ('int', 47))

    def test_32(self):
        """R04.1-Shelf, R09.1-Shelf: release(1), then reserve(49), then reserve(1.0)"""
        self.assertEqual(seen(shelf.release, (1,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.reserve, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_33(self):
        """R06.1-Shelf, R09.1-Shelf: release(2), then reserve(4), then available()"""
        self.assertEqual(seen(shelf.release, (2,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(shelf.reserve, (4,)), ('int', 44))
        self.assertEqual(seen(shelf.available, ()), ('int', 44))

    def test_34(self):
        """R06.1-Shelf, R08.1-Shelf: release(True), then available(), then reserve(2)"""
        self.assertEqual(seen(shelf.release, (True,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 46))

    def test_35(self):
        """R06.1-Shelf, R09.1-Shelf: reserve(1), then release(1), then release(1)"""
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 47))
        self.assertEqual(seen(shelf.release, (1,)), ('int', 48))
        self.assertEqual(seen(shelf.release, (1,), 'OverflowError'), ('refuses', 'OverflowError'))

    def test_36(self):
        """R06.1-Shelf, R09.1-Shelf: reserve(2), then release(2), then available()"""
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 46))
        self.assertEqual(seen(shelf.release, (2,)), ('int', 48))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))

    def test_37(self):
        """R06.1-Shelf, R10.1-Shelf: reserve(3), then release(1), then available()"""
        self.assertEqual(seen(shelf.reserve, (3,)), ('int', 45))
        self.assertEqual(seen(shelf.release, (1,)), ('int', 46))
        self.assertEqual(seen(shelf.available, ()), ('int', 46))

    def test_38(self):
        """R07.1-Shelf, R10.1-Shelf: reserve(4), then release(2), then available()"""
        self.assertEqual(seen(shelf.reserve, (4,)), ('int', 44))
        self.assertEqual(seen(shelf.release, (2,)), ('int', 46))
        self.assertEqual(seen(shelf.available, ()), ('int', 46))

    def test_39(self):
        """R07.1-Shelf, R10.1-Shelf: reserve(5), then release(2), then available()"""
        self.assertEqual(seen(shelf.reserve, (5,)), ('int', 43))
        self.assertEqual(seen(shelf.release, (2,)), ('int', 45))
        self.assertEqual(seen(shelf.available, ()), ('int', 45))

    def test_40(self):
        """R08.1-Shelf, R10.1-Shelf: reserve(5), then release(3), then available()"""
        self.assertEqual(seen(shelf.reserve, (5,)), ('int', 43))
        self.assertEqual(seen(shelf.release, (3,)), ('int', 46))
        self.assertEqual(seen(shelf.available, ()), ('int', 46))

    def test_41(self):
        """R08.1-Shelf, R10.1-Shelf: reserve(6), then release(4), then available()"""
        self.assertEqual(seen(shelf.reserve, (6,)), ('int', 42))
        self.assertEqual(seen(shelf.release, (4,)), ('int', 46))
        self.assertEqual(seen(shelf.available, ()), ('int', 46))

    def test_42(self):
        """R12.1-Shelf: reserve(6), then reserve(6), then available()"""
        self.assertEqual(seen(shelf.reserve, (6,)), ('int', 42))
        self.assertEqual(seen(shelf.reserve, (6,)), ('int', 36))
        self.assertEqual(seen(shelf.available, ()), ('int', 36))

    def test_43(self):
        """R04.1-Shelf: reserve([48]), then reserve(5), then available()"""
        self.assertEqual(seen(shelf.reserve, ([48],), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.reserve, (5,)), ('int', 43))
        self.assertEqual(seen(shelf.available, ()), ('int', 43))

    def test_44(self):
        """R04.1-Shelf, R08.1-Shelf: reserve(64), then release(46), then release([]), then reserve(51), then reserve(55)"""
        self.assertEqual(seen(shelf.reserve, (64,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.release, (46,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(shelf.release, ([],), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.reserve, (51,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.reserve, (55,), 'ValueError'), ('refuses', 'ValueError'))

    def test_45(self):
        """R04.1-Shelf, R08.1-Shelf: reserve({'a': 24}), then release(47), then reserve(2), then release({'a': 48}), then reserve(49)"""
        self.assertEqual(seen(shelf.reserve, ({'a': 24},), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 46))
        self.assertEqual(seen(shelf.release, ({'a': 48},), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'))

    def test_46(self):
        """R04.1-Shelf, R13.1-Shelf: reserve(-1), then reserve(11), then release(2), then reserve(48), then reserve(48), then reserve(14)"""
        self.assertEqual(seen(shelf.reserve, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.reserve, (11,)), ('int', 37))
        self.assertEqual(seen(shelf.release, (2,)), ('int', 39))
        self.assertEqual(seen(shelf.reserve, (48,), 'PermissionError'), ('refuses', 'PermissionError'))
        self.assertEqual(seen(shelf.reserve, (48,), 'PermissionError'), ('refuses', 'PermissionError'))
        self.assertEqual(seen(shelf.reserve, (14,)), ('int', 25))

    def test_47(self):
        """R04.1-Shelf, R05.1-Shelf, R08.1-Shelf: reserve(35), then reserve(2.5), then reserve(48), then release(0), then available(), then release(48)"""
        self.assertEqual(seen(shelf.reserve, (35,)), ('int', 13))
        self.assertEqual(seen(shelf.reserve, (2.5,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.reserve, (48,), 'PermissionError'), ('refuses', 'PermissionError'))
        self.assertEqual(seen(shelf.release, (0,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.available, ()), ('int', 13))
        self.assertEqual(seen(shelf.release, (48,), 'OverflowError'), ('refuses', 'OverflowError'))

    def test_48(self):
        """R08.1-Shelf: available(), then available(), then available(), then reserve(2), then release([1]), then available(), then reserve(24)"""
        self.assertEqual(seen(shelf.available, ()), ('int', 48))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 46))
        self.assertEqual(seen(shelf.release, ([1],), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.available, ()), ('int', 46))
        self.assertEqual(seen(shelf.reserve, (24,)), ('int', 22))

    def test_49(self):
        """R04.1-Shelf, R08.1-Shelf: release('49'), then release(24), then release(2), then available(), then reserve(0), then available(), then release(67)"""
        self.assertEqual(seen(shelf.release, ('49',), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.release, (24,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(shelf.release, (2,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))
        self.assertEqual(seen(shelf.reserve, (0,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))
        self.assertEqual(seen(shelf.release, (67,), 'ValueError'), ('refuses', 'ValueError'))

    def test_50(self):
        """R04.1-Shelf, R08.1-Shelf: release(12), then reserve(49), then release(2.0), then available(), then release(47), then available(), then available()"""
        self.assertEqual(seen(shelf.release, (12,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.release, (2.0,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))

    def test_51(self):
        """R04.1-Shelf, R05.1-Shelf, R08.1-Shelf: reserve(24), then available(), then release(24.5), then reserve(48), then reserve(0), then available(), then available()"""
        self.assertEqual(seen(shelf.reserve, (24,)), ('int', 24))
        self.assertEqual(seen(shelf.available, ()), ('int', 24))
        self.assertEqual(seen(shelf.release, (24.5,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.reserve, (48,), 'PermissionError'), ('refuses', 'PermissionError'))
        self.assertEqual(seen(shelf.reserve, (0,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.available, ()), ('int', 24))
        self.assertEqual(seen(shelf.available, ()), ('int', 24))

    def test_52(self):
        """R04.1-Shelf, R08.1-Shelf: release(5), then release(-1), then release(49), then available(), then available(), then reserve(1), then release(47), then reserve('2')"""
        self.assertEqual(seen(shelf.release, (5,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(shelf.release, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.release, (49,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))
        self.assertEqual(seen(shelf.available, ()), ('int', 48))
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 47))
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'))
        self.assertEqual(seen(shelf.reserve, ('2',), 'ValueError'), ('refuses', 'ValueError'))
