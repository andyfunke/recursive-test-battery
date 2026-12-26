"""From the specification, by key@revision:
R01.1-Meter cascade02-locker:10042003000000000000@adbb2e6820fcdaea2f80375473952961c291600544fd0d0b4b7bd690f182606b
R02.1-Meter cascade02-locker:10042004000000000000@f8a34cdb630cd3bb664f0f11b1928b15ee74556973a7102943b8c2d2fc5239d6
R03.1-Tariff cascade02-locker:10042005000000000000@c88bea09a8fba2cf1714610f3bfdb0ebb02011ecd24bc93e3df4828bb9ca7b47
R04.1-Tariff cascade02-locker:10042006000000000000@04b86e37a08c35900eb369971ffb82bfc5af0f7d400a532448db00b50f901fdb
R05.1-Tariff cascade02-locker:10042007000000000000@3c7cc955b2a97f309fee0e13ca207ea6a40def05f0b4dfdfa7c8b6037bf0151d
R06.1-ROOT cascade02-locker:10042008000000000000@dff7ab845a81ae9506d984568d6f5f74b7d6581a81fbf1804deec9e4dee95570
"""
import unittest
import importlib
import meter
import tariff


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Whole(unittest.TestCase):
    def setUp(self):
        importlib.reload(meter)
        importlib.reload(tariff)

    def test_01(self):
        """R06.1-ROOT: charge(metered)(75,)"""
        self.assertEqual(seen(lambda *a: tariff.charge(meter.metered(*a)), (75,)), ('int', 120))

    def test_02(self):
        """R06.1-ROOT: charge(metered)(76,)"""
        self.assertEqual(seen(lambda *a: tariff.charge(meter.metered(*a)), (76,)), ('int', 240))

    def test_03(self):
        """R06.1-ROOT: charge(metered)(90,)"""
        self.assertEqual(seen(lambda *a: tariff.charge(meter.metered(*a)), (90,)), ('int', 240))

    def test_04(self):
        """R02.1-Meter, R04.1-Tariff, R05.1-Tariff, R06.1-ROOT: charge(metered)(275)"""
        self.assertEqual(seen(lambda *a: tariff.charge(meter.metered(*a)), (275,)), ('int', 550), 'R02.1-Meter R04.1-Tariff R05.1-Tariff+ R06.1-ROOT')

    def test_05(self):
        """R02.1-Meter, R04.1-Tariff, R05.1-Tariff, R06.1-ROOT: charge(metered)(0)"""
        self.assertEqual(seen(lambda *a: tariff.charge(meter.metered(*a)), (0,)), ('int', 0), 'R02.1-Meter R04.1-Tariff R05.1-Tariff R06.1-ROOT')
