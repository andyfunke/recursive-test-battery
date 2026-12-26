"""From the specification, by key@revision:
R03.1-Order cascade10-dispatch:10042005000000000000@4094c5162aed77961cdbd42dab43f8a8f646c5a69d319977ef04f80224a03f0a
R04.1-Order cascade10-dispatch:10042006000000000000@a56a50e776fe4a292f104d15bb6fed556869f16d79bf5697d09dd29accf90077
R05.1-Order cascade10-dispatch:10042007000000000000@47491343bf9980fbeb0abc1b52ec411f8a1c14b4ba766930de614b84e9b15474
"""
import unittest
import importlib
import order


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Order(unittest.TestCase):

    def test_01(self):
        """R03.1-Order, R05.1-Order: boxes(0, 1)"""
        self.assertEqual(seen(order.boxes, (0, 1)), ('int', 1))

    def test_02(self):
        """R03.1-Order, R04.1-Order: boxes(1, 0)"""
        self.assertEqual(seen(order.boxes, (1, 0)), ('int', 1))

    def test_03(self):
        """R03.1-Order: boxes(-1, 1)"""
        self.assertEqual(seen(order.boxes, (-1, 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_04(self):
        """R04.1-Order: boxes(1, -1)"""
        self.assertEqual(seen(order.boxes, (1, -1), 'ValueError'), ('refuses', 'ValueError'))

    def test_05(self):
        """R03.1-Order, R04.1-Order, R05.1-Order: boxes(2, 2)"""
        self.assertEqual(seen(order.boxes, (2, 2)), ('int', 4))

    def test_06(self):
        """R03.1-Order, R04.1-Order, R05.1-Order: boxes(2, 3)"""
        self.assertEqual(seen(order.boxes, (2, 3)), ('int', 5))

    def test_07(self):
        """R03.1-Order, R04.1-Order, R05.1-Order: boxes(3, 2)"""
        self.assertEqual(seen(order.boxes, (3, 2)), ('int', 5))

    def test_08(self):
        """R04.1-Order: boxes(1, 13)"""
        self.assertEqual(seen(order.boxes, (1, 13), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R03.1-Order: boxes(13, 1)"""
        self.assertEqual(seen(order.boxes, (13, 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R03.1-Order, R04.1-Order, R05.1-Order: boxes(12, 12)"""
        self.assertEqual(seen(order.boxes, (12, 12)), ('int', 24))

    def test_11(self):
        """R03.1-Order: boxes('', 0)"""
        self.assertEqual(seen(order.boxes, ('', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R03.1-Order: boxes('1', 0)"""
        self.assertEqual(seen(order.boxes, ('1', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R04.1-Order: boxes(0, '')"""
        self.assertEqual(seen(order.boxes, (0, ''), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R04.1-Order: boxes(0, '1')"""
        self.assertEqual(seen(order.boxes, (0, '1'), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R04.1-Order: boxes(0, 1.0)"""
        self.assertEqual(seen(order.boxes, (0, 1.0), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R04.1-Order: boxes(0, 1.5)"""
        self.assertEqual(seen(order.boxes, (0, 1.5), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R04.1-Order: boxes(0, False)"""
        self.assertEqual(seen(order.boxes, (0, False), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R04.1-Order: boxes(0, None)"""
        self.assertEqual(seen(order.boxes, (0, None), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R04.1-Order: boxes(0, [11])"""
        self.assertEqual(seen(order.boxes, (0, [11]), 'ValueError'), ('refuses', 'ValueError'))

    def test_20(self):
        """R04.1-Order: boxes(0, [])"""
        self.assertEqual(seen(order.boxes, (0, []), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R04.1-Order: boxes(0, b'5')"""
        self.assertEqual(seen(order.boxes, (0, b'5'), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R04.1-Order: boxes(0, {'a': 11})"""
        self.assertEqual(seen(order.boxes, (0, {'a': 11}), 'ValueError'), ('refuses', 'ValueError'))

    def test_23(self):
        """R03.1-Order: boxes(1.0, 0)"""
        self.assertEqual(seen(order.boxes, (1.0, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_24(self):
        """R03.1-Order: boxes(1.5, 0)"""
        self.assertEqual(seen(order.boxes, (1.5, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_25(self):
        """R03.1-Order: boxes(False, 0)"""
        self.assertEqual(seen(order.boxes, (False, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_26(self):
        """R03.1-Order: boxes(None, 0)"""
        self.assertEqual(seen(order.boxes, (None, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_27(self):
        """R03.1-Order: boxes([11], 0)"""
        self.assertEqual(seen(order.boxes, ([11], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_28(self):
        """R03.1-Order: boxes([], 0)"""
        self.assertEqual(seen(order.boxes, ([], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_29(self):
        """R03.1-Order: boxes(b'5', 0)"""
        self.assertEqual(seen(order.boxes, (b'5', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_30(self):
        """R03.1-Order: boxes({'a': 11}, 0)"""
        self.assertEqual(seen(order.boxes, ({'a': 11}, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_31(self):
        """R03.1-Order, R04.1-Order, R05.1-Order: boxes(12, 12) then (-1, 1) then (0, 1) then (12, 12)"""
        self.assertEqual(seen(order.boxes, (12, 12)), ('int', 24))
        self.assertEqual(seen(order.boxes, (-1, 1), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(order.boxes, (0, 1)), ('int', 1))
        self.assertEqual(seen(order.boxes, (12, 12)), ('int', 24))
