"""From the specification, by key@revision:
R05.1-Breaks cascade04-shift:10042007000000000000@1a4e52e3e11c92bd09321cf0d6e94ac71a3bc71fe8f9c6afeda1fc68004d27c0
R06.1-Breaks cascade04-shift:10042008000000000000@8ba0e4c0eec4c8ca5c01d6442697f6c4c76283b305664b9c48fb6d259c7ad223
R07.1-Breaks cascade04-shift:10042009000000000000@bb823f8483d1264395d6c38d38235877a04a3f6b9a4fbb92316ba739139a56d1
R08.1-Breaks cascade04-shift:1004200a000000000000@7a4fb6f99b167ef5dc283d25b03343b9ad135e9ff76acabe10cd8720775bf243
"""
import unittest
import importlib
import breaks


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Breaks(unittest.TestCase):

    def test_01(self):
        """R05.1-Breaks, R07.1-Breaks: net(0, 0)"""
        self.assertEqual(seen(breaks.net, (0, 0)), ('int', 0))

    def test_02(self):
        """R05.1-Breaks: net(-1, 0)"""
        self.assertEqual(seen(breaks.net, (-1, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R07.1-Breaks: net(0, 1)"""
        self.assertEqual(seen(breaks.net, (0, 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_04(self):
        """R05.1-Breaks, R06.1-Breaks, R08.1-Breaks: net(4, 0)"""
        self.assertEqual(seen(breaks.net, (4, 0)), ('int', 4))

    def test_05(self):
        """R06.1-Breaks: net(4, -1)"""
        self.assertEqual(seen(breaks.net, (4, -1), 'ValueError'), ('refuses', 'ValueError'))

    def test_06(self):
        """R05.1-Breaks, R06.1-Breaks, R07.1-Breaks, R08.1-Breaks: net(3, 3)"""
        self.assertEqual(seen(breaks.net, (3, 3)), ('int', 0))

    def test_07(self):
        """R07.1-Breaks: net(3, 4)"""
        self.assertEqual(seen(breaks.net, (3, 4), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R05.1-Breaks, R06.1-Breaks, R08.1-Breaks: net(60, 10)"""
        self.assertEqual(seen(breaks.net, (60, 10)), ('int', 50))

    def test_09(self):
        """R05.1-Breaks, R07.1-Breaks, R08.1-Breaks: net(60, 11)"""
        self.assertEqual(seen(breaks.net, (60, 11)), ('int', 49))

    def test_10(self):
        """R06.1-Breaks, R08.1-Breaks: net(70, 20)"""
        self.assertEqual(seen(breaks.net, (70, 20)), ('int', 50))

    def test_11(self):
        """R06.1-Breaks, R08.1-Breaks: net(1438, 0)"""
        self.assertEqual(seen(breaks.net, (1438, 0)), ('int', 1438))

    def test_12(self):
        """R06.1-Breaks: net(0, 1440)"""
        self.assertEqual(seen(breaks.net, (0, 1440), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R05.1-Breaks: net(1440, 0)"""
        self.assertEqual(seen(breaks.net, (1440, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R05.1-Breaks, R06.1-Breaks: net(1439, 1439)"""
        self.assertEqual(seen(breaks.net, (1439, 1439)), ('int', 0))

    def test_15(self):
        """R05.1-Breaks: net('', 0)"""
        self.assertEqual(seen(breaks.net, ('', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R05.1-Breaks: net('1', 0)"""
        self.assertEqual(seen(breaks.net, ('1', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R06.1-Breaks: net(0, '')"""
        self.assertEqual(seen(breaks.net, (0, ''), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R06.1-Breaks: net(0, '1')"""
        self.assertEqual(seen(breaks.net, (0, '1'), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R06.1-Breaks: net(0, None)"""
        self.assertEqual(seen(breaks.net, (0, None), 'ValueError'), ('refuses', 'ValueError'))

    def test_20(self):
        """R06.1-Breaks: net(0, [1438])"""
        self.assertEqual(seen(breaks.net, (0, [1438]), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R06.1-Breaks: net(0, [])"""
        self.assertEqual(seen(breaks.net, (0, []), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R06.1-Breaks: net(0, b'5')"""
        self.assertEqual(seen(breaks.net, (0, b'5'), 'ValueError'), ('refuses', 'ValueError'))

    def test_23(self):
        """R06.1-Breaks: net(0, {'a': 1438})"""
        self.assertEqual(seen(breaks.net, (0, {'a': 1438}), 'ValueError'), ('refuses', 'ValueError'))

    def test_24(self):
        """R05.1-Breaks: net(1.0, 0)"""
        self.assertEqual(seen(breaks.net, (1.0, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_25(self):
        """R05.1-Breaks: net(1.5, 0)"""
        self.assertEqual(seen(breaks.net, (1.5, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_26(self):
        """R05.1-Breaks: net(False, 0)"""
        self.assertEqual(seen(breaks.net, (False, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_27(self):
        """R05.1-Breaks: net(None, 0)"""
        self.assertEqual(seen(breaks.net, (None, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_28(self):
        """R05.1-Breaks: net([1438], 0)"""
        self.assertEqual(seen(breaks.net, ([1438], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_29(self):
        """R05.1-Breaks: net([], 0)"""
        self.assertEqual(seen(breaks.net, ([], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_30(self):
        """R05.1-Breaks: net(b'5', 0)"""
        self.assertEqual(seen(breaks.net, (b'5', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_31(self):
        """R05.1-Breaks: net({'a': 1438}, 0)"""
        self.assertEqual(seen(breaks.net, ({'a': 1438}, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_32(self):
        """R06.1-Breaks: net(4, True)"""
        self.assertEqual(seen(breaks.net, (4, True), 'ValueError'), ('refuses', 'ValueError'))

    def test_33(self):
        """R05.1-Breaks, R06.1-Breaks, R07.1-Breaks, R08.1-Breaks: net(1438, 0) then (-1, 0) then (0, 0) then (1438, 0)"""
        self.assertEqual(seen(breaks.net, (1438, 0)), ('int', 1438))
        self.assertEqual(seen(breaks.net, (-1, 0), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(breaks.net, (0, 0)), ('int', 0))
        self.assertEqual(seen(breaks.net, (1438, 0)), ('int', 1438))
