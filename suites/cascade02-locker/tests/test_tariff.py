"""From the specification, by key@revision:
R03.1-Tariff cascade02-locker:10042005000000000000@c88bea09a8fba2cf1714610f3bfdb0ebb02011ecd24bc93e3df4828bb9ca7b47
R04.1-Tariff cascade02-locker:10042006000000000000@04b86e37a08c35900eb369971ffb82bfc5af0f7d400a532448db00b50f901fdb
R05.1-Tariff cascade02-locker:10042007000000000000@3c7cc955b2a97f309fee0e13ca207ea6a40def05f0b4dfdfa7c8b6037bf0151d
"""
import unittest
import importlib
import tariff


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Tariff(unittest.TestCase):

    def test_01(self):
        """R03.1-Tariff, R04.1-Tariff: charge(0,)"""
        self.assertEqual(seen(tariff.charge, (0,)), ('int', 0))

    def test_02(self):
        """R03.1-Tariff: charge(-1,)"""
        self.assertEqual(seen(tariff.charge, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R03.1-Tariff, R04.1-Tariff: charge(59,)"""
        self.assertEqual(seen(tariff.charge, (59,)), ('int', 120))

    def test_04(self):
        """R03.1-Tariff, R04.1-Tariff: charge(60,)"""
        self.assertEqual(seen(tariff.charge, (60,)), ('int', 120))

    def test_05(self):
        """R03.1-Tariff, R04.1-Tariff: charge(61,)"""
        self.assertEqual(seen(tariff.charge, (61,)), ('int', 240))

    def test_06(self):
        """R03.1-Tariff, R04.1-Tariff, R05.1-Tariff: charge(240,)"""
        self.assertEqual(seen(tariff.charge, (240,)), ('int', 480))

    def test_07(self):
        """R04.1-Tariff, R05.1-Tariff: charge(241,)"""
        self.assertEqual(seen(tariff.charge, (241,)), ('int', 550))

    def test_08(self):
        """R04.1-Tariff, R05.1-Tariff: charge(900,)"""
        self.assertEqual(seen(tariff.charge, (900,)), ('int', 550))

    def test_09(self):
        """R03.1-Tariff, R05.1-Tariff: charge(1440,)"""
        self.assertEqual(seen(tariff.charge, (1440,)), ('int', 550))

    def test_10(self):
        """R03.1-Tariff: charge(1441,)"""
        self.assertEqual(seen(tariff.charge, (1441,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R03.1-Tariff: charge('',)"""
        self.assertEqual(seen(tariff.charge, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R03.1-Tariff: charge('1',)"""
        self.assertEqual(seen(tariff.charge, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R03.1-Tariff: charge(1.0,)"""
        self.assertEqual(seen(tariff.charge, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R03.1-Tariff: charge(1.5,)"""
        self.assertEqual(seen(tariff.charge, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R03.1-Tariff: charge(False,)"""
        self.assertEqual(seen(tariff.charge, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R03.1-Tariff: charge(None,)"""
        self.assertEqual(seen(tariff.charge, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R03.1-Tariff: charge([119],)"""
        self.assertEqual(seen(tariff.charge, ([119],), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R03.1-Tariff: charge([],)"""
        self.assertEqual(seen(tariff.charge, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R03.1-Tariff: charge(b'5',)"""
        self.assertEqual(seen(tariff.charge, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_20(self):
        """R03.1-Tariff: charge({'a': 119},)"""
        self.assertEqual(seen(tariff.charge, ({'a': 119},), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R03.1-Tariff, R04.1-Tariff, R05.1-Tariff: charge(900,) then (-1,) then (0,) then (900,)"""
        self.assertEqual(seen(tariff.charge, (900,)), ('int', 550))
        self.assertEqual(seen(tariff.charge, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(tariff.charge, (0,)), ('int', 0))
        self.assertEqual(seen(tariff.charge, (900,)), ('int', 550))
