"""From the specification, by key@revision:
R09.1-Blocks cascade04-shift:1004200b000000000000@714367e65c62f78358e226c454d31c8c8fe92e2c72ea23792961c9a28ab1510b
R10.1-Blocks cascade04-shift:1004200c000000000000@2e12fe9f0ddbc700aefce89e8a8f66fd901ca87816b21f1af66695447570e9bf
"""
import unittest
import importlib
import blocks


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Blocks(unittest.TestCase):

    def test_01(self):
        """R09.1-Blocks, R10.1-Blocks: quarters(0,)"""
        self.assertEqual(seen(blocks.quarters, (0,)), ('int', 0))

    def test_02(self):
        """R09.1-Blocks: quarters(-1,)"""
        self.assertEqual(seen(blocks.quarters, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R09.1-Blocks, R10.1-Blocks: quarters(15,)"""
        self.assertEqual(seen(blocks.quarters, (15,)), ('int', 1))

    def test_04(self):
        """R09.1-Blocks, R10.1-Blocks: quarters(16,)"""
        self.assertEqual(seen(blocks.quarters, (16,)), ('int', 2))

    def test_05(self):
        """R09.1-Blocks, R10.1-Blocks: quarters(30,)"""
        self.assertEqual(seen(blocks.quarters, (30,)), ('int', 2))

    def test_06(self):
        """R09.1-Blocks, R10.1-Blocks: quarters(1439,)"""
        self.assertEqual(seen(blocks.quarters, (1439,)), ('int', 96))

    def test_07(self):
        """R09.1-Blocks: quarters(1440,)"""
        self.assertEqual(seen(blocks.quarters, (1440,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R09.1-Blocks: quarters('',)"""
        self.assertEqual(seen(blocks.quarters, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R09.1-Blocks: quarters('1',)"""
        self.assertEqual(seen(blocks.quarters, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R09.1-Blocks: quarters(1.0,)"""
        self.assertEqual(seen(blocks.quarters, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R09.1-Blocks: quarters(1.5,)"""
        self.assertEqual(seen(blocks.quarters, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R09.1-Blocks: quarters(False,)"""
        self.assertEqual(seen(blocks.quarters, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R09.1-Blocks: quarters(None,)"""
        self.assertEqual(seen(blocks.quarters, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R09.1-Blocks: quarters([1438],)"""
        self.assertEqual(seen(blocks.quarters, ([1438],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R09.1-Blocks: quarters([],)"""
        self.assertEqual(seen(blocks.quarters, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R09.1-Blocks: quarters(b'5',)"""
        self.assertEqual(seen(blocks.quarters, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R09.1-Blocks: quarters({'a': 1438},)"""
        self.assertEqual(seen(blocks.quarters, ({'a': 1438},), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R09.1-Blocks, R10.1-Blocks: quarters(1439,) then (-1,) then (0,) then (1439,)"""
        self.assertEqual(seen(blocks.quarters, (1439,)), ('int', 96))
        self.assertEqual(seen(blocks.quarters, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(blocks.quarters, (0,)), ('int', 0))
        self.assertEqual(seen(blocks.quarters, (1439,)), ('int', 96))
