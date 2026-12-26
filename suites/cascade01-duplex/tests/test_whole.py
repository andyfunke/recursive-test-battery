"""From the specification, by key@revision:
R03.1-Ink cascade01-duplex:10042005000000000000@7e58090cd46bc542238bc03fed3dfd824667aa938c27c5205beb075144fca78d
R04.1-Ink cascade01-duplex:10042006000000000000@5270f49162c230e1a22eee55d11b97808b52b6854ed2a2b3bb92358d0e578527
R01.1-Sheets cascade01-duplex:10042003000000000000@f1c354b67936e10361b3117a5f5fe9ce405f92b26a19baa7eda84688177e00e7
R02.1-Sheets cascade01-duplex:10042004000000000000@90c054a189cb4e434a0147b3869cd191f3dfda9de176a3feafc291fd93a07a7c
R05.1-ROOT cascade01-duplex:10042007000000000000@2592439e36c4505db40a90cc7ae5e972fc83f294ab5d65667a0a22b9b39ead78
"""
import unittest
import importlib
import ink
import sheets


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Whole(unittest.TestCase):

    def test_01(self):
        """R05.1-ROOT: ink(sheets)(2,)"""
        self.assertEqual(seen(lambda *a: ink.ink(sheets.sheets(*a)), (2,)), ('int', 7))

    def test_02(self):
        """R02.1-Sheets, R04.1-Ink, R05.1-ROOT: ink(sheets)(3,)"""
        self.assertEqual(seen(lambda *a: ink.ink(sheets.sheets(*a)), (3,)), ('int', 14), 'R02.1-Sheets R04.1-Ink R05.1-ROOT')

    def test_03(self):
        """R05.1-ROOT: ink(sheets)(4,)"""
        self.assertEqual(seen(lambda *a: ink.ink(sheets.sheets(*a)), (4,)), ('int', 14))
