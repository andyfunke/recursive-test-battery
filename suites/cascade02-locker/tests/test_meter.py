"""From the specification, by key@revision:
R01.1-Meter cascade02-locker:10042003000000000000@adbb2e6820fcdaea2f80375473952961c291600544fd0d0b4b7bd690f182606b
R02.1-Meter cascade02-locker:10042004000000000000@f8a34cdb630cd3bb664f0f11b1928b15ee74556973a7102943b8c2d2fc5239d6
"""
import unittest
import importlib
import meter


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Meter(unittest.TestCase):

    def test_01(self):
        """R01.1-Meter, R02.1-Meter: metered(0,)"""
        self.assertEqual(seen(meter.metered, (0,)), ('int', 0))

    def test_02(self):
        """R01.1-Meter: metered(-1,)"""
        self.assertEqual(seen(meter.metered, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R01.1-Meter, R02.1-Meter: metered(10,)"""
        self.assertEqual(seen(meter.metered, (10,)), ('int', 0))

    def test_04(self):
        """R01.1-Meter, R02.1-Meter: metered(15,)"""
        self.assertEqual(seen(meter.metered, (15,)), ('int', 0))

    def test_05(self):
        """R01.1-Meter, R02.1-Meter: metered(16,)"""
        self.assertEqual(seen(meter.metered, (16,)), ('int', 1))

    def test_06(self):
        """R01.1-Meter, R02.1-Meter: metered(1440,)"""
        self.assertEqual(seen(meter.metered, (1440,)), ('int', 1425))

    def test_07(self):
        """R01.1-Meter: metered(1441,)"""
        self.assertEqual(seen(meter.metered, (1441,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R01.1-Meter: metered('',)"""
        self.assertEqual(seen(meter.metered, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R01.1-Meter: metered('1',)"""
        self.assertEqual(seen(meter.metered, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R01.1-Meter: metered(1.0,)"""
        self.assertEqual(seen(meter.metered, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R01.1-Meter: metered(1.5,)"""
        self.assertEqual(seen(meter.metered, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R01.1-Meter: metered(False,)"""
        self.assertEqual(seen(meter.metered, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R01.1-Meter: metered(None,)"""
        self.assertEqual(seen(meter.metered, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R01.1-Meter: metered([1439],)"""
        self.assertEqual(seen(meter.metered, ([1439],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R01.1-Meter: metered([],)"""
        self.assertEqual(seen(meter.metered, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R01.1-Meter: metered(b'5',)"""
        self.assertEqual(seen(meter.metered, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R01.1-Meter: metered({'a': 1439},)"""
        self.assertEqual(seen(meter.metered, ({'a': 1439},), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R01.1-Meter, R02.1-Meter: metered(1440,) then (-1,) then (0,) then (1440,)"""
        self.assertEqual(seen(meter.metered, (1440,)), ('int', 1425))
        self.assertEqual(seen(meter.metered, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(meter.metered, (0,)), ('int', 0))
        self.assertEqual(seen(meter.metered, (1440,)), ('int', 1425))
