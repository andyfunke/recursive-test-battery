"""From the specification, by key@revision:
R08.1-Invoice cascade07-printshop:1004200a000000000000@b935aed59969648af118658720fc177bf24180c92ad73e5453bc84d4609bdad5
R09.1-Invoice cascade07-printshop:1004200b000000000000@92f3ce0962f700775b357c753929f36a278119a453b3362b821177ef94d9d067
R10.1-Invoice cascade07-printshop:1004200c000000000000@10cbb5476bb93e6c6f06643615c8c7dff9dfac19bc5749ac9bcb91dfd386f15d
"""
import unittest
import importlib
import invoice


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Invoice(unittest.TestCase):

    def test_01(self):
        """R08.1-Invoice, R09.1-Invoice: due(0,)"""
        self.assertEqual(seen(invoice.due, (0,)), ('int', 0))

    def test_02(self):
        """R08.1-Invoice: due(-1,)"""
        self.assertEqual(seen(invoice.due, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R08.1-Invoice, R09.1-Invoice, R10.1-Invoice: due(1,)"""
        self.assertEqual(seen(invoice.due, (1,)), ('int', 26))

    def test_04(self):
        """R08.1-Invoice, R09.1-Invoice, R10.1-Invoice: due(38,)"""
        self.assertEqual(seen(invoice.due, (38,)), ('int', 63))

    def test_05(self):
        """R08.1-Invoice, R10.1-Invoice: due(39,)"""
        self.assertEqual(seen(invoice.due, (39,)), ('int', 64))

    def test_06(self):
        """R08.1-Invoice, R10.1-Invoice: due(6800,)"""
        self.assertEqual(seen(invoice.due, (6800,)), ('int', 6825))

    def test_07(self):
        """R08.1-Invoice: due(6801,)"""
        self.assertEqual(seen(invoice.due, (6801,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R08.1-Invoice: due('',)"""
        self.assertEqual(seen(invoice.due, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R08.1-Invoice: due('1',)"""
        self.assertEqual(seen(invoice.due, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R08.1-Invoice: due(1.0,)"""
        self.assertEqual(seen(invoice.due, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R08.1-Invoice: due(1.5,)"""
        self.assertEqual(seen(invoice.due, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R08.1-Invoice: due(False,)"""
        self.assertEqual(seen(invoice.due, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R08.1-Invoice: due(None,)"""
        self.assertEqual(seen(invoice.due, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R08.1-Invoice: due([12],)"""
        self.assertEqual(seen(invoice.due, ([12],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R08.1-Invoice: due([],)"""
        self.assertEqual(seen(invoice.due, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R08.1-Invoice: due(b'5',)"""
        self.assertEqual(seen(invoice.due, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R08.1-Invoice: due({'a': 12},)"""
        self.assertEqual(seen(invoice.due, ({'a': 12},), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R08.1-Invoice, R09.1-Invoice, R10.1-Invoice: due(6800,) then (-1,) then (0,) then (6800,)"""
        self.assertEqual(seen(invoice.due, (6800,)), ('int', 6825))
        self.assertEqual(seen(invoice.due, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(invoice.due, (0,)), ('int', 0))
        self.assertEqual(seen(invoice.due, (6800,)), ('int', 6825))
