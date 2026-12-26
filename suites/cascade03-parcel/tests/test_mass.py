"""From the specification, by key@revision:
R03.1-Mass cascade03-parcel:10042005000000000000@d81ca533c027d1997a0fbb03083cdd1e1689768860444bc68c0141717ab3ff95
R04.1-Mass cascade03-parcel:10042006000000000000@d0cca401095df44550be43c8b8f5b322b0881c71b9322db58f1c6d2b91045df5
R05.1-Mass cascade03-parcel:10042007000000000000@cc1330f0b0f1373b776f108200a993396496cb6760de9ee9272cb4dc80818893
"""
import unittest
import importlib
import mass


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Mass(unittest.TestCase):

    def test_01(self):
        """R03.1-Mass: heavier(0, 1)"""
        self.assertEqual(seen(mass.heavier, (0, 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_02(self):
        """R04.1-Mass: heavier(1, -1)"""
        self.assertEqual(seen(mass.heavier, (1, -1), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R03.1-Mass, R05.1-Mass: heavier(1, 1)"""
        self.assertEqual(seen(mass.heavier, (1, 1)), ('int', 1))

    def test_04(self):
        """R03.1-Mass, R05.1-Mass: heavier(1, 3)"""
        self.assertEqual(seen(mass.heavier, (1, 3)), ('int', 3))

    def test_05(self):
        """R03.1-Mass, R04.1-Mass, R05.1-Mass: heavier(3, 1)"""
        self.assertEqual(seen(mass.heavier, (3, 1)), ('int', 3))

    def test_06(self):
        """R03.1-Mass, R04.1-Mass, R05.1-Mass: heavier(3, 4)"""
        self.assertEqual(seen(mass.heavier, (3, 4)), ('int', 4))

    def test_07(self):
        """R03.1-Mass, R04.1-Mass, R05.1-Mass: heavier(1, 10)"""
        self.assertEqual(seen(mass.heavier, (1, 10)), ('int', 10))

    def test_08(self):
        """R04.1-Mass: heavier(1, 11)"""
        self.assertEqual(seen(mass.heavier, (1, 11), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R03.1-Mass, R04.1-Mass: heavier(20, 0)"""
        self.assertEqual(seen(mass.heavier, (20, 0)), ('int', 20))

    def test_10(self):
        """R03.1-Mass: heavier(21, 2)"""
        self.assertEqual(seen(mass.heavier, (21, 2), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R03.1-Mass: heavier('', 0)"""
        self.assertEqual(seen(mass.heavier, ('', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R03.1-Mass: heavier('1', 0)"""
        self.assertEqual(seen(mass.heavier, ('1', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R03.1-Mass: heavier(1.0, 0)"""
        self.assertEqual(seen(mass.heavier, (1.0, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R03.1-Mass: heavier(1.5, 0)"""
        self.assertEqual(seen(mass.heavier, (1.5, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R03.1-Mass: heavier(None, 0)"""
        self.assertEqual(seen(mass.heavier, (None, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R03.1-Mass: heavier(True, 0)"""
        self.assertEqual(seen(mass.heavier, (True, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R03.1-Mass: heavier([10], 0)"""
        self.assertEqual(seen(mass.heavier, ([10], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R03.1-Mass: heavier([], 0)"""
        self.assertEqual(seen(mass.heavier, ([], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R03.1-Mass: heavier(b'5', 0)"""
        self.assertEqual(seen(mass.heavier, (b'5', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_20(self):
        """R03.1-Mass: heavier({'a': 10}, 0)"""
        self.assertEqual(seen(mass.heavier, ({'a': 10}, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R04.1-Mass: heavier(1, '')"""
        self.assertEqual(seen(mass.heavier, (1, ''), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R04.1-Mass: heavier(1, '1')"""
        self.assertEqual(seen(mass.heavier, (1, '1'), 'ValueError'), ('refuses', 'ValueError'))

    def test_23(self):
        """R04.1-Mass: heavier(1, 1.0)"""
        self.assertEqual(seen(mass.heavier, (1, 1.0), 'ValueError'), ('refuses', 'ValueError'))

    def test_24(self):
        """R04.1-Mass: heavier(1, 1.5)"""
        self.assertEqual(seen(mass.heavier, (1, 1.5), 'ValueError'), ('refuses', 'ValueError'))

    def test_25(self):
        """R04.1-Mass: heavier(1, False)"""
        self.assertEqual(seen(mass.heavier, (1, False), 'ValueError'), ('refuses', 'ValueError'))

    def test_26(self):
        """R04.1-Mass: heavier(1, None)"""
        self.assertEqual(seen(mass.heavier, (1, None), 'ValueError'), ('refuses', 'ValueError'))

    def test_27(self):
        """R04.1-Mass: heavier(1, [10])"""
        self.assertEqual(seen(mass.heavier, (1, [10]), 'ValueError'), ('refuses', 'ValueError'))

    def test_28(self):
        """R04.1-Mass: heavier(1, [])"""
        self.assertEqual(seen(mass.heavier, (1, []), 'ValueError'), ('refuses', 'ValueError'))

    def test_29(self):
        """R04.1-Mass: heavier(1, b'5')"""
        self.assertEqual(seen(mass.heavier, (1, b'5'), 'ValueError'), ('refuses', 'ValueError'))

    def test_30(self):
        """R04.1-Mass: heavier(1, {'a': 10})"""
        self.assertEqual(seen(mass.heavier, (1, {'a': 10}), 'ValueError'), ('refuses', 'ValueError'))

    def test_31(self):
        """R03.1-Mass, R04.1-Mass, R05.1-Mass: heavier(20, 0) then (0, 1) then (1, 1) then (20, 0)"""
        self.assertEqual(seen(mass.heavier, (20, 0)), ('int', 20))
        self.assertEqual(seen(mass.heavier, (0, 1), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(mass.heavier, (1, 1)), ('int', 1))
        self.assertEqual(seen(mass.heavier, (20, 0)), ('int', 20))
