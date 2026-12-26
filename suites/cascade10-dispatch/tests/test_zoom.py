"""From the specification, by key@revision:
R19.1-Zoom cascade10-dispatch:10042015000000000000@1e1da8f1e36a840eecf160f7c6396907c3162607e6234fa2eaed35b6fa99aa58
R20.1-Zoom cascade10-dispatch:10042016000000000000@b89949b75d80783fc76be76abae0412a9b443617affa571fa06f4ea213e9033a
"""
import unittest
import importlib
import zoom


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Zoom(unittest.TestCase):

    def test_01(self):
        """R19.1-Zoom, R20.1-Zoom: pitch(0,)"""
        self.assertEqual(seen(zoom.pitch, (0,)), ('int', 10))

    def test_02(self):
        """R19.1-Zoom: pitch(-1,)"""
        self.assertEqual(seen(zoom.pitch, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R19.1-Zoom, R20.1-Zoom: pitch(1,)"""
        self.assertEqual(seen(zoom.pitch, (1,)), ('int', 20))

    def test_04(self):
        """R19.1-Zoom: pitch(2,)"""
        self.assertEqual(seen(zoom.pitch, (2,), 'ValueError'), ('refuses', 'ValueError'))

    def test_05(self):
        """R19.1-Zoom: pitch('',)"""
        self.assertEqual(seen(zoom.pitch, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_06(self):
        """R19.1-Zoom: pitch('1',)"""
        self.assertEqual(seen(zoom.pitch, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R19.1-Zoom: pitch(1.0,)"""
        self.assertEqual(seen(zoom.pitch, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R19.1-Zoom: pitch(False,)"""
        self.assertEqual(seen(zoom.pitch, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R19.1-Zoom: pitch(None,)"""
        self.assertEqual(seen(zoom.pitch, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R19.1-Zoom: pitch([10],)"""
        self.assertEqual(seen(zoom.pitch, ([10],), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R19.1-Zoom: pitch([],)"""
        self.assertEqual(seen(zoom.pitch, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R19.1-Zoom: pitch(b'5',)"""
        self.assertEqual(seen(zoom.pitch, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R19.1-Zoom: pitch({'a': 10},)"""
        self.assertEqual(seen(zoom.pitch, ({'a': 10},), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R19.1-Zoom, R20.1-Zoom: pitch(1,) then (-1,) then (0,) then (1,)"""
        self.assertEqual(seen(zoom.pitch, (1,)), ('int', 20))
        self.assertEqual(seen(zoom.pitch, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(zoom.pitch, (0,)), ('int', 10))
        self.assertEqual(seen(zoom.pitch, (1,)), ('int', 20))
