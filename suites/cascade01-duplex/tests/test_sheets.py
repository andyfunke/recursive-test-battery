"""From the specification, by key@revision:
R01.1-Sheets cascade01-duplex:10042003000000000000@f1c354b67936e10361b3117a5f5fe9ce405f92b26a19baa7eda84688177e00e7
R02.1-Sheets cascade01-duplex:10042004000000000000@90c054a189cb4e434a0147b3869cd191f3dfda9de176a3feafc291fd93a07a7c
"""
import unittest
import importlib
import sheets


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Sheets(unittest.TestCase):

    def test_01(self):
        """R01.1-Sheets, R02.1-Sheets: sheets(0,)"""
        self.assertEqual(seen(sheets.sheets, (0,)), ('int', 0))

    def test_02(self):
        """R01.1-Sheets: sheets(-1,)"""
        self.assertEqual(seen(sheets.sheets, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R01.1-Sheets, R02.1-Sheets: sheets(2,)"""
        self.assertEqual(seen(sheets.sheets, (2,)), ('int', 1))

    def test_04(self):
        """R01.1-Sheets, R02.1-Sheets: sheets(3,)"""
        self.assertEqual(seen(sheets.sheets, (3,)), ('int', 2))

    def test_05(self):
        """R01.1-Sheets, R02.1-Sheets: sheets(4,)"""
        self.assertEqual(seen(sheets.sheets, (4,)), ('int', 2))

    def test_06(self):
        """R01.1-Sheets, R02.1-Sheets: sheets(500,)"""
        self.assertEqual(seen(sheets.sheets, (500,)), ('int', 250))

    def test_07(self):
        """R01.1-Sheets: sheets(501,)"""
        self.assertEqual(seen(sheets.sheets, (501,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R01.1-Sheets: sheets('',)"""
        self.assertEqual(seen(sheets.sheets, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R01.1-Sheets: sheets('1',)"""
        self.assertEqual(seen(sheets.sheets, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R01.1-Sheets: sheets(1.0,)"""
        self.assertEqual(seen(sheets.sheets, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R01.1-Sheets: sheets(1.5,)"""
        self.assertEqual(seen(sheets.sheets, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R01.1-Sheets: sheets(None,)"""
        self.assertEqual(seen(sheets.sheets, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R01.1-Sheets: sheets(True,)"""
        self.assertEqual(seen(sheets.sheets, (True,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R01.1-Sheets: sheets([1],)"""
        self.assertEqual(seen(sheets.sheets, ([1],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R01.1-Sheets: sheets([],)"""
        self.assertEqual(seen(sheets.sheets, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R01.1-Sheets: sheets(b'5',)"""
        self.assertEqual(seen(sheets.sheets, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R01.1-Sheets: sheets({'a': 1},)"""
        self.assertEqual(seen(sheets.sheets, ({'a': 1},), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R01.1-Sheets, R02.1-Sheets: sheets(500,) then (-1,) then (0,) then (500,)"""
        self.assertEqual(seen(sheets.sheets, (500,)), ('int', 250))
        self.assertEqual(seen(sheets.sheets, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(sheets.sheets, (0,)), ('int', 0))
        self.assertEqual(seen(sheets.sheets, (500,)), ('int', 250))
