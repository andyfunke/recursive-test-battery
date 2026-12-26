"""From the specification, by key@revision:
R01.1-Clock cascade04-shift:10042003000000000000@8c721fa91522e4309ed01fe7456c8e59a2e8e32164d8d27bbd99fc9c2a40bc1b
R02.1-Clock cascade04-shift:10042004000000000000@cee646127da187ea11bebd9e86aa6d9240150340dd5b40fb3328d9ce71e30d1c
R03.1-Clock cascade04-shift:10042005000000000000@d630e496e495745d26deb2fd0773e0557b83b08301d6662259cab814199dcd44
R04.1-Clock cascade04-shift:10042006000000000000@7dc0edf6c528c9da080f958eada2ded69b994a664018b07d274f1407db71bc11
"""
import unittest
import importlib
import clock


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Clock(unittest.TestCase):

    def test_01(self):
        """R01.1-Clock, R02.1-Clock, R04.1-Clock: span(0, 0)"""
        self.assertEqual(seen(clock.span, (0, 0)), ('int', 0))

    def test_02(self):
        """R01.1-Clock: span(-1, 0)"""
        self.assertEqual(seen(clock.span, (-1, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R02.1-Clock: span(0, -1)"""
        self.assertEqual(seen(clock.span, (0, -1), 'ValueError'), ('refuses', 'ValueError'))

    def test_04(self):
        """R01.1-Clock, R02.1-Clock, R03.1-Clock, R04.1-Clock: span(20, 20)"""
        self.assertEqual(seen(clock.span, (20, 20)), ('int', 0))

    def test_05(self):
        """R01.1-Clock, R02.1-Clock, R04.1-Clock: span(20, 21)"""
        self.assertEqual(seen(clock.span, (20, 21)), ('int', 1))

    def test_06(self):
        """R01.1-Clock, R03.1-Clock, R04.1-Clock: span(30, 30)"""
        self.assertEqual(seen(clock.span, (30, 30)), ('int', 0))

    def test_07(self):
        """R01.1-Clock, R03.1-Clock: span(1400, 10)"""
        self.assertEqual(seen(clock.span, (1400, 10)), ('int', 50))

    def test_08(self):
        """R02.1-Clock, R03.1-Clock: span(1400, 11)"""
        self.assertEqual(seen(clock.span, (1400, 11)), ('int', 51))

    def test_09(self):
        """R02.1-Clock, R03.1-Clock: span(1410, 20)"""
        self.assertEqual(seen(clock.span, (1410, 20)), ('int', 50))

    def test_10(self):
        """R01.1-Clock, R02.1-Clock, R04.1-Clock: span(0, 1439)"""
        self.assertEqual(seen(clock.span, (0, 1439)), ('int', 1439))

    def test_11(self):
        """R02.1-Clock: span(0, 1440)"""
        self.assertEqual(seen(clock.span, (0, 1440), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R01.1-Clock: span(1440, 0)"""
        self.assertEqual(seen(clock.span, (1440, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R01.1-Clock, R03.1-Clock: span(1439, 1438)"""
        self.assertEqual(seen(clock.span, (1439, 1438)), ('int', 1439))

    def test_14(self):
        """R01.1-Clock: span('', 0)"""
        self.assertEqual(seen(clock.span, ('', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R01.1-Clock: span('1', 0)"""
        self.assertEqual(seen(clock.span, ('1', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R02.1-Clock: span(0, '')"""
        self.assertEqual(seen(clock.span, (0, ''), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R02.1-Clock: span(0, '1')"""
        self.assertEqual(seen(clock.span, (0, '1'), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R02.1-Clock: span(0, 1.0)"""
        self.assertEqual(seen(clock.span, (0, 1.0), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R02.1-Clock: span(0, 1.5)"""
        self.assertEqual(seen(clock.span, (0, 1.5), 'ValueError'), ('refuses', 'ValueError'))

    def test_20(self):
        """R02.1-Clock: span(0, False)"""
        self.assertEqual(seen(clock.span, (0, False), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R02.1-Clock: span(0, None)"""
        self.assertEqual(seen(clock.span, (0, None), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R02.1-Clock: span(0, [1438])"""
        self.assertEqual(seen(clock.span, (0, [1438]), 'ValueError'), ('refuses', 'ValueError'))

    def test_23(self):
        """R02.1-Clock: span(0, [])"""
        self.assertEqual(seen(clock.span, (0, []), 'ValueError'), ('refuses', 'ValueError'))

    def test_24(self):
        """R02.1-Clock: span(0, b'5')"""
        self.assertEqual(seen(clock.span, (0, b'5'), 'ValueError'), ('refuses', 'ValueError'))

    def test_25(self):
        """R02.1-Clock: span(0, {'a': 1438})"""
        self.assertEqual(seen(clock.span, (0, {'a': 1438}), 'ValueError'), ('refuses', 'ValueError'))

    def test_26(self):
        """R01.1-Clock: span(1.0, 0)"""
        self.assertEqual(seen(clock.span, (1.0, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_27(self):
        """R01.1-Clock: span(1.5, 0)"""
        self.assertEqual(seen(clock.span, (1.5, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_28(self):
        """R01.1-Clock: span(False, 0)"""
        self.assertEqual(seen(clock.span, (False, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_29(self):
        """R01.1-Clock: span(None, 0)"""
        self.assertEqual(seen(clock.span, (None, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_30(self):
        """R01.1-Clock: span([1438], 0)"""
        self.assertEqual(seen(clock.span, ([1438], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_31(self):
        """R01.1-Clock: span([], 0)"""
        self.assertEqual(seen(clock.span, ([], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_32(self):
        """R01.1-Clock: span(b'5', 0)"""
        self.assertEqual(seen(clock.span, (b'5', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_33(self):
        """R01.1-Clock: span({'a': 1438}, 0)"""
        self.assertEqual(seen(clock.span, ({'a': 1438}, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_34(self):
        """R01.1-Clock, R02.1-Clock, R03.1-Clock, R04.1-Clock: span(1439, 1438) then (-1, 0) then (0, 0) then (1439, 1438)"""
        self.assertEqual(seen(clock.span, (1439, 1438)), ('int', 1439))
        self.assertEqual(seen(clock.span, (-1, 0), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(clock.span, (0, 0)), ('int', 0))
        self.assertEqual(seen(clock.span, (1439, 1438)), ('int', 1439))
