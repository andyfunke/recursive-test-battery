"""From the specification, by key@revision:
R01.1-Duration constellation:10032003000000000000@7cf596a933e78520bb0ed40793156bd65ebd8368c200da926d463bb52d2b3304
R01.2-Duration constellation:10032004000000000000@7607a8b631db582ac219a68483269c69d452365f294bda73731109ec9488ed26
R01.3-Duration constellation:10032005000000000000@da6012b3fcf0edb2ab9380a30349bfb98049ea79fe77e7e634cc7a96a1436738
R02.1-Duration constellation:10032006000000000000@e825b01a6f5ad4acaae4094c65ff4b9780be31494f0c4c7abf14306f6d574d02
R02.2-Duration constellation:10032007000000000000@88f8cd54cdaa4e598255c29ef051c836c873fbea7e99f8215cf8fbd6a1ffac86
R03.1-Duration constellation:10032008000000000000@6cc60b57fc8c9c7f73895898ffccca53f635ad5a4db1f7dabb8ad558e2f79e22
R03.2-Duration constellation:10032009000000000000@18216f820105672ed0be337739dd1cc4b0e7086718038150fb5bf7b582366596
"""
import unittest
import importlib
import duration


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Duration(unittest.TestCase):

    def test_01(self):
        """R01.2-Duration, R02.1-Duration, R03.1-Duration, R03.2-Duration: billable_minutes(0, 0)"""
        self.assertEqual(seen(duration.billable_minutes, (0, 0)), ('int', 0))

    def test_02(self):
        """R03.1-Duration: billable_minutes(-1, 0)"""
        self.assertEqual(seen(duration.billable_minutes, (-1, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R03.2-Duration: billable_minutes(0, -1)"""
        self.assertEqual(seen(duration.billable_minutes, (0, -1), 'ValueError'), ('refuses', 'ValueError'))

    def test_04(self):
        """R01.1-Duration, R02.1-Duration, R03.1-Duration: billable_minutes(600, 605)"""
        self.assertEqual(seen(duration.billable_minutes, (600, 605)), ('int', 0))

    def test_05(self):
        """R01.1-Duration, R02.1-Duration: billable_minutes(600, 610)"""
        self.assertEqual(seen(duration.billable_minutes, (600, 610)), ('int', 0))

    def test_06(self):
        """R01.1-Duration, R02.1-Duration, R03.1-Duration: billable_minutes(600, 611)"""
        self.assertEqual(seen(duration.billable_minutes, (600, 611)), ('int', 11))

    def test_07(self):
        """R01.1-Duration, R02.2-Duration, R03.2-Duration: billable_minutes(600, 660)"""
        self.assertEqual(seen(duration.billable_minutes, (600, 660)), ('int', 60))

    def test_08(self):
        """R01.1-Duration, R02.2-Duration, R03.2-Duration: billable_minutes(600, 661)"""
        self.assertEqual(seen(duration.billable_minutes, (600, 661)), ('int', 61))

    def test_09(self):
        """R01.1-Duration, R02.1-Duration, R03.1-Duration, R03.2-Duration: billable_minutes(601, 661)"""
        self.assertEqual(seen(duration.billable_minutes, (601, 661)), ('int', 60))

    def test_10(self):
        """R01.1-Duration, R01.2-Duration: billable_minutes(700, 699)"""
        self.assertEqual(seen(duration.billable_minutes, (700, 699)), ('int', 1439))

    def test_11(self):
        """R01.2-Duration, R01.3-Duration, R02.1-Duration: billable_minutes(700, 700)"""
        self.assertEqual(seen(duration.billable_minutes, (700, 700)), ('int', 0))

    def test_12(self):
        """R01.1-Duration, R02.2-Duration, R03.1-Duration, R03.2-Duration: billable_minutes(0, 1439)"""
        self.assertEqual(seen(duration.billable_minutes, (0, 1439)), ('int', 1439))

    def test_13(self):
        """R01.2-Duration, R03.1-Duration, R03.2-Duration: billable_minutes(1439, 0)"""
        self.assertEqual(seen(duration.billable_minutes, (1439, 0)), ('int', 0))

    def test_14(self):
        """R03.2-Duration: billable_minutes(0, 1440)"""
        self.assertEqual(seen(duration.billable_minutes, (0, 1440), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R03.1-Duration: billable_minutes(1440, 0)"""
        self.assertEqual(seen(duration.billable_minutes, (1440, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R01.2-Duration: billable_minutes(1435, 6)"""
        self.assertEqual(seen(duration.billable_minutes, (1435, 6)), ('int', 11))

    def test_17(self):
        """R01.2-Duration: billable_minutes(1429, 20)"""
        self.assertEqual(seen(duration.billable_minutes, (1429, 20)), ('int', 31))

    def test_18(self):
        """R01.2-Duration: billable_minutes(1430, 20)"""
        self.assertEqual(seen(duration.billable_minutes, (1430, 20)), ('int', 30))

    def test_19(self):
        """R01.2-Duration: billable_minutes(1431, 21)"""
        self.assertEqual(seen(duration.billable_minutes, (1431, 21)), ('int', 30))

    def test_20(self):
        """R03.2-Duration: billable_minutes(0, 2000)"""
        self.assertEqual(seen(duration.billable_minutes, (0, 2000), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R03.1-Duration: billable_minutes(2000, 0)"""
        self.assertEqual(seen(duration.billable_minutes, (2000, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R03.1-Duration: billable_minutes('', 0)"""
        self.assertEqual(seen(duration.billable_minutes, ('', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_23(self):
        """R03.1-Duration: billable_minutes('1', 0)"""
        self.assertEqual(seen(duration.billable_minutes, ('1', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_24(self):
        """R03.2-Duration: billable_minutes(0, '')"""
        self.assertEqual(seen(duration.billable_minutes, (0, ''), 'ValueError'), ('refuses', 'ValueError'))

    def test_25(self):
        """R03.2-Duration: billable_minutes(0, '1')"""
        self.assertEqual(seen(duration.billable_minutes, (0, '1'), 'ValueError'), ('refuses', 'ValueError'))

    def test_26(self):
        """R03.2-Duration: billable_minutes(0, 1.0)"""
        self.assertEqual(seen(duration.billable_minutes, (0, 1.0), 'ValueError'), ('refuses', 'ValueError'))

    def test_27(self):
        """R03.2-Duration: billable_minutes(0, 1.5)"""
        self.assertEqual(seen(duration.billable_minutes, (0, 1.5), 'ValueError'), ('refuses', 'ValueError'))

    def test_28(self):
        """R03.2-Duration: billable_minutes(0, False)"""
        self.assertEqual(seen(duration.billable_minutes, (0, False), 'ValueError'), ('refuses', 'ValueError'))

    def test_29(self):
        """R03.2-Duration: billable_minutes(0, None)"""
        self.assertEqual(seen(duration.billable_minutes, (0, None), 'ValueError'), ('refuses', 'ValueError'))

    def test_30(self):
        """R03.2-Duration: billable_minutes(0, [10])"""
        self.assertEqual(seen(duration.billable_minutes, (0, [10]), 'ValueError'), ('refuses', 'ValueError'))

    def test_31(self):
        """R03.2-Duration: billable_minutes(0, [])"""
        self.assertEqual(seen(duration.billable_minutes, (0, []), 'ValueError'), ('refuses', 'ValueError'))

    def test_32(self):
        """R03.2-Duration: billable_minutes(0, b'5')"""
        self.assertEqual(seen(duration.billable_minutes, (0, b'5'), 'ValueError'), ('refuses', 'ValueError'))

    def test_33(self):
        """R03.2-Duration: billable_minutes(0, {'a': 10})"""
        self.assertEqual(seen(duration.billable_minutes, (0, {'a': 10}), 'ValueError'), ('refuses', 'ValueError'))

    def test_34(self):
        """R03.1-Duration: billable_minutes(1.0, 0)"""
        self.assertEqual(seen(duration.billable_minutes, (1.0, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_35(self):
        """R03.1-Duration: billable_minutes(1.5, 0)"""
        self.assertEqual(seen(duration.billable_minutes, (1.5, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_36(self):
        """R03.1-Duration: billable_minutes(False, 0)"""
        self.assertEqual(seen(duration.billable_minutes, (False, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_37(self):
        """R03.1-Duration: billable_minutes(None, 0)"""
        self.assertEqual(seen(duration.billable_minutes, (None, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_38(self):
        """R03.1-Duration: billable_minutes([10], 0)"""
        self.assertEqual(seen(duration.billable_minutes, ([10], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_39(self):
        """R03.1-Duration: billable_minutes([], 0)"""
        self.assertEqual(seen(duration.billable_minutes, ([], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_40(self):
        """R03.1-Duration: billable_minutes(b'5', 0)"""
        self.assertEqual(seen(duration.billable_minutes, (b'5', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_41(self):
        """R03.1-Duration: billable_minutes({'a': 10}, 0)"""
        self.assertEqual(seen(duration.billable_minutes, ({'a': 10}, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_42(self):
        """R01.1-Duration, R01.2-Duration, R01.3-Duration, R02.1-Duration, R02.2-Duration, R03.1-Duration, R03.2-Duration: billable_minutes(700, 699) then (-1, 0) then (0, 0) then (700, 699)"""
        self.assertEqual(seen(duration.billable_minutes, (700, 699)), ('int', 1439))
        self.assertEqual(seen(duration.billable_minutes, (-1, 0), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(duration.billable_minutes, (0, 0)), ('int', 0))
        self.assertEqual(seen(duration.billable_minutes, (700, 699)), ('int', 1439))
