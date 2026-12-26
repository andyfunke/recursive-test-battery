"""From the specification, by key@revision:
R06.1-Bar cascade08-chart:10042008000000000000@208af7b686784dee374853714b8f7551458793957f1efe9853d2de0e8660618d
R07.1-Bar cascade08-chart:10042009000000000000@e4e771f3b5c4ce0d0a2b9514987fdcb649d9c813bd7c6a58492c00a12577aaea
R08.1-Bar cascade08-chart:1004200a000000000000@cd528e65bef8b3c113918e4a5c052885cd14f6abc6f937ea881963332f30c1d6
"""
import unittest
import importlib
import bar


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Bar(unittest.TestCase):

    def test_01(self):
        """R06.1-Bar, R08.1-Bar: height(0, 100)"""
        self.assertEqual(seen(bar.height, (0, 100)), ('int', 0))

    def test_02(self):
        """R07.1-Bar: height(1, 99)"""
        self.assertEqual(seen(bar.height, (1, 99), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R06.1-Bar: height(-1, 100)"""
        self.assertEqual(seen(bar.height, (-1, 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_04(self):
        """R06.1-Bar, R07.1-Bar, R08.1-Bar: height(1, 100)"""
        self.assertEqual(seen(bar.height, (1, 100)), ('int', 1))

    def test_05(self):
        """R06.1-Bar, R07.1-Bar, R08.1-Bar: height(99, 101)"""
        self.assertEqual(seen(bar.height, (99, 101)), ('int', 98))

    def test_06(self):
        """R07.1-Bar: height(1, 201)"""
        self.assertEqual(seen(bar.height, (1, 201), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R06.1-Bar, R07.1-Bar, R08.1-Bar: height(50, 200)"""
        self.assertEqual(seen(bar.height, (50, 200)), ('int', 25))

    def test_08(self):
        """R06.1-Bar, R07.1-Bar, R08.1-Bar: height(51, 200)"""
        self.assertEqual(seen(bar.height, (51, 200)), ('int', 25))

    def test_09(self):
        """R07.1-Bar, R08.1-Bar: height(52, 200)"""
        self.assertEqual(seen(bar.height, (52, 200)), ('int', 26))

    def test_10(self):
        """R06.1-Bar, R07.1-Bar, R08.1-Bar: height(400, 100)"""
        self.assertEqual(seen(bar.height, (400, 100)), ('int', 100))

    def test_11(self):
        """R06.1-Bar: height(401, 100)"""
        self.assertEqual(seen(bar.height, (401, 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R07.1-Bar: height(0, '')"""
        self.assertEqual(seen(bar.height, (0, ''), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R07.1-Bar: height(0, '1')"""
        self.assertEqual(seen(bar.height, (0, '1'), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R07.1-Bar: height(0, 100.0)"""
        self.assertEqual(seen(bar.height, (0, 100.0), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R07.1-Bar: height(0, 100.5)"""
        self.assertEqual(seen(bar.height, (0, 100.5), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R07.1-Bar: height(0, None)"""
        self.assertEqual(seen(bar.height, (0, None), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R07.1-Bar: height(0, [100])"""
        self.assertEqual(seen(bar.height, (0, [100]), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R07.1-Bar: height(0, [])"""
        self.assertEqual(seen(bar.height, (0, []), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R07.1-Bar: height(0, b'5')"""
        self.assertEqual(seen(bar.height, (0, b'5'), 'ValueError'), ('refuses', 'ValueError'))

    def test_20(self):
        """R07.1-Bar: height(0, {'a': 100})"""
        self.assertEqual(seen(bar.height, (0, {'a': 100}), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R06.1-Bar: height('', 100)"""
        self.assertEqual(seen(bar.height, ('', 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R06.1-Bar: height('1', 100)"""
        self.assertEqual(seen(bar.height, ('1', 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_23(self):
        """R06.1-Bar: height(1.0, 100)"""
        self.assertEqual(seen(bar.height, (1.0, 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_24(self):
        """R06.1-Bar: height(1.5, 100)"""
        self.assertEqual(seen(bar.height, (1.5, 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_25(self):
        """R06.1-Bar: height(False, 100)"""
        self.assertEqual(seen(bar.height, (False, 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_26(self):
        """R06.1-Bar: height(None, 100)"""
        self.assertEqual(seen(bar.height, (None, 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_27(self):
        """R06.1-Bar: height([100], 100)"""
        self.assertEqual(seen(bar.height, ([100], 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_28(self):
        """R06.1-Bar: height([], 100)"""
        self.assertEqual(seen(bar.height, ([], 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_29(self):
        """R06.1-Bar: height(b'5', 100)"""
        self.assertEqual(seen(bar.height, (b'5', 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_30(self):
        """R06.1-Bar: height({'a': 100}, 100)"""
        self.assertEqual(seen(bar.height, ({'a': 100}, 100), 'ValueError'), ('refuses', 'ValueError'))

    def test_31(self):
        """R06.1-Bar, R07.1-Bar, R08.1-Bar: height(400, 100) then (1, 99) then (0, 100) then (400, 100)"""
        self.assertEqual(seen(bar.height, (400, 100)), ('int', 100))
        self.assertEqual(seen(bar.height, (1, 99), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(bar.height, (0, 100)), ('int', 0))
        self.assertEqual(seen(bar.height, (400, 100)), ('int', 100))
