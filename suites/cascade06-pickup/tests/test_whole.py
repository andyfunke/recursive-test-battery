"""From the specification, by key@revision:
R01.1-Pack cascade06-pickup:10042003000000000000@13363335a3b1ef16a833ebccdf0ce2d7a1d1e3e4391cafea27db40a2670f99e4
R02.1-Pack cascade06-pickup:10042004000000000000@0b3f8bfa8b81d3ca6d979c93b6a69c3b044cd42f17fe9bf946a85578848b34b0
R03.1-Shelf cascade06-pickup:10042005000000000000@95c93becf4aae74a221436360524c42f1f6645f326bf79b0731625d19073819c
R04.1-Shelf cascade06-pickup:10042006000000000000@60bbfc288e1ebc5fbdd40c983f29a7e36ed2d2aac4f293229afcf5b339cf48c0
R05.1-Shelf cascade06-pickup:10042007000000000000@e34004a635aab73023d57f7e09f1beb6ed6969cea061ff1b7540324094a58dbb
R06.1-Shelf cascade06-pickup:10042008000000000000@ad1fc4c556107242b514d74dff5df63920d4ffb69f23d4346c53f4b1d68fb280
R07.1-Shelf cascade06-pickup:10042009000000000000@c8b72f2267beab6ad0fd8ee06d8e7740024101a86702ce34e3b6aa304d7f55aa
R08.1-Shelf cascade06-pickup:1004200a000000000000@6c8469915258c5d491bbc7ba922ce0fa55d12b4fe7d2aa2310318e2a169b5b30
R09.1-Shelf cascade06-pickup:1004200b000000000000@1e3168d8ec775e2e3d1246a822244eb8fd5d5631c38446f64163b415ba81df77
R10.1-Shelf cascade06-pickup:1004200c000000000000@d9c9c5a5322be4c02531127a797211766bda54b726cd45e2618453ef2d69dc2e
R11.1-Shelf cascade06-pickup:1004200d000000000000@5093c0a8b627da4b6592c1df3259ba50e3fb150d21f4971433ed02adde6e9745
R12.1-Shelf cascade06-pickup:1004200e000000000000@97cbcc97282543c5c15777169e88657c1a34ece1aa8f5f3121a1c41ad273c505
R13.1-Shelf cascade06-pickup:1004200f000000000000@02566034a3be560a8003ed379f87d557e92afba70a859b4a6e36ff159ebda514
R14.1-ROOT cascade06-pickup:10042010000000000000@dfaee8d2e232ba28dd6465dda262ded25c9657b4fc8ed7fb0641495beb38e48c
"""
import unittest
import importlib
import pack
import shelf


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Whole(unittest.TestCase):
    def setUp(self):
        importlib.reload(pack)
        importlib.reload(shelf)

    def test_01(self):
        """R14.1-ROOT: reserve(pieces)(2)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (2,)), ('int', 36))

    def test_02(self):
        """R14.1-ROOT: reserve(pieces)(3)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (3,)), ('int', 30))

    def test_03(self):
        """R14.1-ROOT: reserve(pieces)(1), then reserve(pieces)(2)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 42))
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (2,)), ('int', 30))

    def test_04(self):
        """R01.1-Pack, R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(1), then release(2), then available(), then reserve(0), then available(), then reserve(pieces)(8), then available(), then reserve(pieces)(0), then reserve(pieces)(1), then release(47), then release(49), then reserve(pieces)(3)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 42), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (2,)), ('int', 44), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 44), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 44), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (8,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 44), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (0,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 38), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.release, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (3,)), ('int', 20), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')

    def test_05(self):
        """R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(8), then release(1), then release(2), then reserve(48), then available(), then available(), then reserve(1), then reserve(0), then reserve(2), then available(), then release(49), then release(48)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (8,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (1,)), ('int', 1), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.release, (2,)), ('int', 3), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (48,), 'PermissionError'), ('refuses', 'PermissionError'), 'R05.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 3), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 3), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 2), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 0), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(shelf.release, (48,)), ('int', 48), 'R10.1-Shelf R11.1-Shelf')

    def test_06(self):
        """R01.1-Pack, R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(5), then available(), then release(47), then reserve(pieces)(2), then reserve(-1), then reserve(pieces)(3), then release(2), then available(), then release(47), then reserve(pieces)(0), then available(), then release(1)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (5,)), ('int', 18), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 18), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (2,)), ('int', 6), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.reserve, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (3,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (2,)), ('int', 8), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 8), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (0,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 8), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (1,)), ('int', 9), 'R10.1-Shelf R11.1-Shelf')

    def test_07(self):
        """R01.1-Pack, R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(-1), then reserve(pieces)(6), then reserve(pieces)(2), then reserve(49), then release(48), then available(), then reserve(1), then release(-1), then reserve(pieces)(8), then reserve(pieces)(-1), then available()"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (6,)), ('int', 12), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (2,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.release, (48,)), ('int', 48), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 48), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 47), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.release, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (8,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 47), 'R12.1-Shelf')

    def test_08(self):
        """R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(8), then available(), then release(0), then release(1), then release(47), then reserve(pieces)(7), then available(), then reserve(47), then reserve(49), then reserve(pieces)(1)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (8,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(shelf.release, (1,)), ('int', 1), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.release, (47,)), ('int', 48), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (7,)), ('int', 6), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 6), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (47,), 'PermissionError'), ('refuses', 'PermissionError'), 'R05.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')

    def test_09(self):
        """R01.1-Pack, R02.1-Pack, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(8), then reserve(pieces)(4), then release(-1), then available(), then reserve(pieces)(9), then release(47), then release(48), then reserve(1)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (8,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (4,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (9,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (47,)), ('int', 47), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.release, (48,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 46), 'R06.1-Shelf R07.1-Shelf')

    def test_10(self):
        """R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(8), then available(), then release(2), then available(), then reserve(1), then release(48), then release(0), then reserve(pieces)(7), then reserve(-1), then available(), then reserve(pieces)(2), then available()"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (8,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (2,)), ('int', 2), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 2), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 1), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.release, (48,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.release, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (7,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.reserve, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 1), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (2,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 1), 'R12.1-Shelf')

    def test_11(self):
        """R02.1-Pack, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(7), then available(), then release(47), then reserve(pieces)(5), then available(), then release(49), then available(), then release(2), then reserve(pieces)(8)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (7,)), ('int', 6), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 6), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (5,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 6), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 6), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (2,)), ('int', 8), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (8,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')

    def test_12(self):
        """R01.1-Pack, R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(1), then reserve(pieces)(-1), then release(1), then reserve(pieces)(3), then reserve(pieces)(4), then available(), then reserve(pieces)(6), then reserve(-1), then release(0), then release(47)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 42), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (1,)), ('int', 43), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (3,)), ('int', 25), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (4,)), ('int', 1), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 1), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (6,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.reserve, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.release, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(shelf.release, (47,)), ('int', 48), 'R10.1-Shelf R11.1-Shelf')

    def test_13(self):
        """R01.1-Pack, R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(48), then release(48), then release(47), then reserve(pieces)(9), then reserve(49), then reserve(pieces)(8), then available(), then release(2), then available(), then reserve(pieces)(2), then available(), then available()"""
        self.assertEqual(seen(shelf.reserve, (48,)), ('int', 0), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.release, (48,)), ('int', 48), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (9,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (8,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (2,)), ('int', 2), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 2), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (2,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 2), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 2), 'R12.1-Shelf')

    def test_14(self):
        """R02.1-Pack, R04.1-Shelf, R06.1-Shelf, R07.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(2), then release(47), then available(), then available(), then reserve(pieces)(5), then available(), then reserve(pieces)(1), then available(), then reserve(0), then release(48), then available(), then available()"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (2,)), ('int', 36), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 36), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 36), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (5,)), ('int', 6), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 6), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.release, (48,)), ('int', 48), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 48), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 48), 'R12.1-Shelf')

    def test_15(self):
        """R01.1-Pack, R04.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(47), then available(), then release(49), then reserve(pieces)(0), then available(), then reserve(0), then reserve(1), then available()"""
        self.assertEqual(seen(shelf.reserve, (47,)), ('int', 1), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 1), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (0,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 1), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 0), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')

    def test_16(self):
        """R01.1-Pack, R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(24), then release(48), then reserve(pieces)(9), then available(), then reserve(pieces)(9), then reserve(pieces)(3), then reserve(pieces)(5), then reserve(24), then available(), then available(), then release(2), then reserve(0)"""
        self.assertEqual(seen(shelf.reserve, (24,)), ('int', 24), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.release, (48,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (9,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 24), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (9,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (3,)), ('int', 6), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (5,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.reserve, (24,), 'PermissionError'), ('refuses', 'PermissionError'), 'R05.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 6), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 6), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (2,)), ('int', 8), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')

    def test_17(self):
        """R02.1-Pack, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: available(), then available(), then reserve(pieces)(8), then release(1), then reserve(pieces)(1), then release(48), then release(2)"""
        self.assertEqual(seen(shelf.available, ()), ('int', 48), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 48), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (8,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (1,)), ('int', 1), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (48,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.release, (2,)), ('int', 3), 'R10.1-Shelf R11.1-Shelf')

    def test_18(self):
        """R01.1-Pack, R02.1-Pack, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: release(1), then reserve(pieces)(3), then reserve(pieces)(5), then available(), then available(), then available(), then available(), then reserve(1), then release(24), then reserve(pieces)(0)"""
        self.assertEqual(seen(shelf.release, (1,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (3,)), ('int', 30), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (5,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (1,), 'PermissionError'), ('refuses', 'PermissionError'), 'R05.1-Shelf')
        self.assertEqual(seen(shelf.release, (24,)), ('int', 24), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (0,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')

    def test_19(self):
        """R01.1-Pack, R02.1-Pack, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R09.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(9), then release(48), then release(0), then reserve(pieces)(1), then available(), then reserve(2), then reserve(pieces)(9)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (9,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (48,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.release, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 42), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 42), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 40), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (9,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')

    def test_20(self):
        """R02.1-Pack, R04.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(1), then release(47), then release(2), then release(49), then reserve(2), then available(), then available(), then reserve(pieces)(2), then reserve(49)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 42), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.release, (2,)), ('int', 44), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.release, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 42), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 42), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 42), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (2,)), ('int', 30), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')

    def test_21(self):
        """R02.1-Pack, R06.1-Shelf, R07.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: available(), then release(47), then reserve(pieces)(8), then release(24), then release(1), then reserve(pieces)(1), then reserve(pieces)(3), then release(48), then available()"""
        self.assertEqual(seen(shelf.available, ()), ('int', 48), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (8,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (24,)), ('int', 24), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.release, (1,)), ('int', 25), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 19), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (3,)), ('int', 1), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (48,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 1), 'R12.1-Shelf')

    def test_22(self):
        """R01.1-Pack, R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(6), then reserve(pieces)(2), then reserve(pieces)(4), then available(), then reserve(49), then reserve(pieces)(0), then available(), then available(), then reserve(pieces)(8), then available()"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (6,)), ('int', 12), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (2,)), ('int', 0), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (4,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (0,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (8,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.available, ()), ('int', 0), 'R12.1-Shelf')

    def test_23(self):
        """R02.1-Pack, R04.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(4), then release(24), then available(), then reserve(2), then reserve(pieces)(4), then reserve(pieces)(1), then reserve(1), then available(), then reserve(1), then release(0), then reserve(0), then release(1)"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (4,)), ('int', 24), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (24,)), ('int', 48), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 48), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 46), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (4,)), ('int', 22), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 16), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 15), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 15), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 14), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.release, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.release, (1,)), ('int', 15), 'R10.1-Shelf R11.1-Shelf')

    def test_24(self):
        """R02.1-Pack, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R14.1-ROOT: reserve(24), then release(48), then release(0), then release(2), then reserve(pieces)(4), then reserve(2)"""
        self.assertEqual(seen(shelf.reserve, (24,)), ('int', 24), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.release, (48,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.release, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(shelf.release, (2,)), ('int', 26), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (4,)), ('int', 2), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 0), 'R06.1-Shelf R07.1-Shelf')

    def test_25(self):
        """R02.1-Pack, R04.1-Shelf, R06.1-Shelf, R07.1-Shelf, R09.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(1), then reserve(pieces)(1), then release(24), then reserve(-1), then available(), then reserve(1), then reserve(pieces)(1)"""
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 47), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 41), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (24,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 41), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (1,)), ('int', 40), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 34), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')

    def test_26(self):
        """R01.1-Pack, R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(24), then available(), then reserve(pieces)(-1), then reserve(pieces)(3), then reserve(24), then release(2), then available(), then reserve(49), then available()"""
        self.assertEqual(seen(shelf.reserve, (24,)), ('int', 24), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 24), 'R12.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Pack R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (3,)), ('int', 6), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.reserve, (24,), 'PermissionError'), ('refuses', 'PermissionError'), 'R05.1-Shelf')
        self.assertEqual(seen(shelf.release, (2,)), ('int', 8), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 8), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 8), 'R12.1-Shelf')

    def test_27(self):
        """R02.1-Pack, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R09.1-Shelf, R10.1-Shelf, R11.1-Shelf, R12.1-Shelf, R14.1-ROOT: release(48), then reserve(48), then reserve(pieces)(6), then release(1), then release(0), then reserve(24), then available(), then release(24), then reserve(24), then release(49)"""
        self.assertEqual(seen(shelf.release, (48,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (48,)), ('int', 0), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (6,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (1,)), ('int', 1), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.release, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (24,), 'PermissionError'), ('refuses', 'PermissionError'), 'R05.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 1), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (24,)), ('int', 25), 'R10.1-Shelf R11.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (24,)), ('int', 1), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(shelf.release, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')

    def test_28(self):
        """R02.1-Pack, R04.1-Shelf, R05.1-Shelf, R06.1-Shelf, R07.1-Shelf, R09.1-Shelf, R12.1-Shelf, R14.1-ROOT: release(2), then reserve(pieces)(3), then reserve(pieces)(2), then reserve(pieces)(5), then release(47), then available(), then release(47), then reserve(49), then reserve(2), then reserve(pieces)(7)"""
        self.assertEqual(seen(shelf.release, (2,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (3,)), ('int', 30), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (2,)), ('int', 18), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (5,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 18), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (47,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 16), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (7,), 'PermissionError'), ('refuses', 'PermissionError'), 'R02.1-Pack R05.1-Shelf R14.1-ROOT')

    def test_29(self):
        """R04.1-Shelf, R08.1-Shelf, R09.1-Shelf, R12.1-Shelf: release(2), then available(), then release(49), then reserve(0)"""
        self.assertEqual(seen(shelf.release, (2,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 48), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.release, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')

    def test_30(self):
        """R02.1-Pack, R04.1-Shelf, R06.1-Shelf, R07.1-Shelf, R08.1-Shelf, R09.1-Shelf, R12.1-Shelf, R14.1-ROOT: reserve(pieces)(1), then release(0), then available(), then reserve(2), then reserve(pieces)(4), then reserve(49), then release(48), then available(), then available(), then available()"""
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (1,)), ('int', 42), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.release, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R08.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 42), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.reserve, (2,)), ('int', 40), 'R06.1-Shelf R07.1-Shelf')
        self.assertEqual(seen(lambda *a: shelf.reserve(pack.pieces(*a)), (4,)), ('int', 16), 'R02.1-Pack R06.1-Shelf R07.1-Shelf R14.1-ROOT')
        self.assertEqual(seen(shelf.reserve, (49,), 'ValueError'), ('refuses', 'ValueError'), 'R04.1-Shelf')
        self.assertEqual(seen(shelf.release, (48,), 'OverflowError'), ('refuses', 'OverflowError'), 'R09.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 16), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 16), 'R12.1-Shelf')
        self.assertEqual(seen(shelf.available, ()), ('int', 16), 'R12.1-Shelf')
