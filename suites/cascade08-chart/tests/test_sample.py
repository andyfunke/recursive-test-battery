"""From the specification, by key@revision:
R03.1-Sample cascade08-chart:10042005000000000000@916abe7ac166358b479930bc671035c9be5408b6022f70ff00b82eaf9b5bc771
R04.1-Sample cascade08-chart:10042006000000000000@122ec141dfafa11d5bd754a6c46d7e80a052a028590a9b730f6864d49763cbae
R05.1-Sample cascade08-chart:10042007000000000000@7fed2b40fc3491aa6b4e3228b00629f7a85bff7c583c39ccb2d41f453232d753
"""
import unittest
import importlib
import sample


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Sample(unittest.TestCase):

    def test_01(self):
        """R03.1-Sample, R05.1-Sample: sample(0, 0)"""
        self.assertEqual(seen(sample.sample, (0, 0)), ('int', 0))

    def test_02(self):
        """R03.1-Sample: sample(-1, 0)"""
        self.assertEqual(seen(sample.sample, (-1, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R03.1-Sample, R04.1-Sample, R05.1-Sample: sample(1, 0)"""
        self.assertEqual(seen(sample.sample, (1, 0)), ('int', 1))

    def test_04(self):
        """R04.1-Sample: sample(1, -1)"""
        self.assertEqual(seen(sample.sample, (1, -1), 'ValueError'), ('refuses', 'ValueError'))

    def test_05(self):
        """R03.1-Sample, R04.1-Sample, R05.1-Sample: sample(10, 14)"""
        self.assertEqual(seen(sample.sample, (10, 14)), ('int', 24))

    def test_06(self):
        """R03.1-Sample, R04.1-Sample, R05.1-Sample: sample(10, 15)"""
        self.assertEqual(seen(sample.sample, (10, 15)), ('int', 25))

    def test_07(self):
        """R03.1-Sample, R04.1-Sample, R05.1-Sample: sample(25, 0)"""
        self.assertEqual(seen(sample.sample, (25, 0)), ('int', 25))

    def test_08(self):
        """R03.1-Sample: sample(201, 0)"""
        self.assertEqual(seen(sample.sample, (201, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R04.1-Sample: sample(1, 201)"""
        self.assertEqual(seen(sample.sample, (1, 201), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R03.1-Sample, R04.1-Sample, R05.1-Sample: sample(200, 200)"""
        self.assertEqual(seen(sample.sample, (200, 200)), ('int', 400))

    def test_11(self):
        """R03.1-Sample: sample('', 0)"""
        self.assertEqual(seen(sample.sample, ('', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R03.1-Sample: sample('1', 0)"""
        self.assertEqual(seen(sample.sample, ('1', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R04.1-Sample: sample(0, '')"""
        self.assertEqual(seen(sample.sample, (0, ''), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R04.1-Sample: sample(0, '1')"""
        self.assertEqual(seen(sample.sample, (0, '1'), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R04.1-Sample: sample(0, 1.0)"""
        self.assertEqual(seen(sample.sample, (0, 1.0), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R04.1-Sample: sample(0, 1.5)"""
        self.assertEqual(seen(sample.sample, (0, 1.5), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R04.1-Sample: sample(0, False)"""
        self.assertEqual(seen(sample.sample, (0, False), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R04.1-Sample: sample(0, None)"""
        self.assertEqual(seen(sample.sample, (0, None), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R04.1-Sample: sample(0, [100])"""
        self.assertEqual(seen(sample.sample, (0, [100]), 'ValueError'), ('refuses', 'ValueError'))

    def test_20(self):
        """R04.1-Sample: sample(0, [])"""
        self.assertEqual(seen(sample.sample, (0, []), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R04.1-Sample: sample(0, b'5')"""
        self.assertEqual(seen(sample.sample, (0, b'5'), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R04.1-Sample: sample(0, {'a': 100})"""
        self.assertEqual(seen(sample.sample, (0, {'a': 100}), 'ValueError'), ('refuses', 'ValueError'))

    def test_23(self):
        """R03.1-Sample: sample(1.0, 0)"""
        self.assertEqual(seen(sample.sample, (1.0, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_24(self):
        """R03.1-Sample: sample(1.5, 0)"""
        self.assertEqual(seen(sample.sample, (1.5, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_25(self):
        """R03.1-Sample: sample(False, 0)"""
        self.assertEqual(seen(sample.sample, (False, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_26(self):
        """R03.1-Sample: sample(None, 0)"""
        self.assertEqual(seen(sample.sample, (None, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_27(self):
        """R03.1-Sample: sample([100], 0)"""
        self.assertEqual(seen(sample.sample, ([100], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_28(self):
        """R03.1-Sample: sample([], 0)"""
        self.assertEqual(seen(sample.sample, ([], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_29(self):
        """R03.1-Sample: sample(b'5', 0)"""
        self.assertEqual(seen(sample.sample, (b'5', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_30(self):
        """R03.1-Sample: sample({'a': 100}, 0)"""
        self.assertEqual(seen(sample.sample, ({'a': 100}, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_31(self):
        """R03.1-Sample, R04.1-Sample, R05.1-Sample: sample(200, 200) then (-1, 0) then (0, 0) then (200, 200)"""
        self.assertEqual(seen(sample.sample, (200, 200)), ('int', 400))
        self.assertEqual(seen(sample.sample, (-1, 0), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(sample.sample, (0, 0)), ('int', 0))
        self.assertEqual(seen(sample.sample, (200, 200)), ('int', 400))
