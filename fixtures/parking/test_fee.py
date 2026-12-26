"""From the specification, by key@revision:
R04.1-Fee constellation:1003200a000000000000@bd1fddadf5f8c051bbff38158f056a3b101de62f59cd9d9e426bd13331ff1a94
R05.1-Fee constellation:1003200b000000000000@66a882c5fbfd08256ac0da22c7e9ae48d94de584321230fadbef33ff70a58bde
R06.1-Fee constellation:1003200c000000000000@ea6968b349e672bec0f0f18aa49f3f7d515653c0529da1d3a34002bc69012554
"""
import unittest
import importlib
import fee


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Fee(unittest.TestCase):

    def test_01(self):
        """R04.1-Fee, R06.1-Fee: fee_cents(0,)"""
        self.assertEqual(seen(fee.fee_cents, (0,)), ('int', 0))

    def test_02(self):
        """R06.1-Fee: fee_cents(-1,)"""
        self.assertEqual(seen(fee.fee_cents, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R04.1-Fee: fee_cents(30,)"""
        self.assertEqual(seen(fee.fee_cents, (30,)), ('int', 150))

    def test_04(self):
        """R04.1-Fee, R06.1-Fee: fee_cents(31,)"""
        self.assertEqual(seen(fee.fee_cents, (31,)), ('int', 300))

    def test_05(self):
        """R04.1-Fee, R06.1-Fee: fee_cents(60,)"""
        self.assertEqual(seen(fee.fee_cents, (60,)), ('int', 300))

    def test_06(self):
        """R04.1-Fee, R05.1-Fee: fee_cents(390,)"""
        self.assertEqual(seen(fee.fee_cents, (390,)), ('int', 1950))

    def test_07(self):
        """R04.1-Fee, R05.1-Fee: fee_cents(391,)"""
        self.assertEqual(seen(fee.fee_cents, (391,)), ('int', 2000))

    def test_08(self):
        """R04.1-Fee, R05.1-Fee: fee_cents(1439,)"""
        self.assertEqual(seen(fee.fee_cents, (1439,)), ('int', 2000))

    def test_09(self):
        """R06.1-Fee: fee_cents('',)"""
        self.assertEqual(seen(fee.fee_cents, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R06.1-Fee: fee_cents('1',)"""
        self.assertEqual(seen(fee.fee_cents, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R06.1-Fee: fee_cents(1.0,)"""
        self.assertEqual(seen(fee.fee_cents, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R06.1-Fee: fee_cents(1.5,)"""
        self.assertEqual(seen(fee.fee_cents, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R06.1-Fee: fee_cents(None,)"""
        self.assertEqual(seen(fee.fee_cents, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R06.1-Fee: fee_cents(True,)"""
        self.assertEqual(seen(fee.fee_cents, (True,), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R06.1-Fee: fee_cents([1000],)"""
        self.assertEqual(seen(fee.fee_cents, ([1000],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R06.1-Fee: fee_cents([],)"""
        self.assertEqual(seen(fee.fee_cents, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R06.1-Fee: fee_cents(b'5',)"""
        self.assertEqual(seen(fee.fee_cents, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R06.1-Fee: fee_cents({'a': 1000},)"""
        self.assertEqual(seen(fee.fee_cents, ({'a': 1000},), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R04.1-Fee, R05.1-Fee, R06.1-Fee: fee_cents(391,) then (-1,) then (0,) then (391,)"""
        self.assertEqual(seen(fee.fee_cents, (391,)), ('int', 2000))
        self.assertEqual(seen(fee.fee_cents, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(fee.fee_cents, (0,)), ('int', 0))
        self.assertEqual(seen(fee.fee_cents, (391,)), ('int', 2000))
