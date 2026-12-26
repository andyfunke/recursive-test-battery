"""From the specification, by key@revision:
R21.1-Panel cascade10-dispatch:10042017000000000000@90b1b0fa8d90fac7d4e71fd326e1168790b311bb55338ef180d01297b36f87cf
R22.1-Panel cascade10-dispatch:10042018000000000000@f1f4058626c298918c27731adea7165828c1b168fcab6d7ff0445c5525df8386
R23.1-Panel cascade10-dispatch:10042019000000000000@72f9af46b82f4e423e2a960821719fb705f04405ad32337400fa567ce935cc5d
R19.1-Zoom cascade10-dispatch:10042015000000000000@1e1da8f1e36a840eecf160f7c6396907c3162607e6234fa2eaed35b6fa99aa58
R20.1-Zoom cascade10-dispatch:10042016000000000000@b89949b75d80783fc76be76abae0412a9b443617affa571fa06f4ea213e9033a
R03.1-Order cascade10-dispatch:10042005000000000000@4094c5162aed77961cdbd42dab43f8a8f646c5a69d319977ef04f80224a03f0a
R04.1-Order cascade10-dispatch:10042006000000000000@a56a50e776fe4a292f104d15bb6fed556869f16d79bf5697d09dd29accf90077
R05.1-Order cascade10-dispatch:10042007000000000000@47491343bf9980fbeb0abc1b52ec411f8a1c14b4ba766930de614b84e9b15474
R06.1-Depot cascade10-dispatch:10042008000000000000@ed9cd398c3157e66bc689e04090e320d3e1c97d6813dd9605ea5f62fdee4893d
R07.1-Depot cascade10-dispatch:10042009000000000000@546e1fff0da209f56f6a4d72da300af41189736271dc21a85fd2d750a3b4c649
R08.1-Depot cascade10-dispatch:1004200a000000000000@2577c755aa4852c7440724a9f0c82e4e2be707f1364189ff4a7cce91d51f4740
R09.1-Depot cascade10-dispatch:1004200b000000000000@20e7e8be407132880756a6d1b6bf9ce8836de29c33dcc438ec9c59c7f8ac6637
R10.1-Depot cascade10-dispatch:1004200c000000000000@5ff8e6f217b549856c274a48d333963a1b4f3125d1b912fe22c57be4175cc687
R11.1-Depot cascade10-dispatch:1004200d000000000000@afbd64288a2a3d1ddc616cf03e76ad69d1dddaff0e317db9b5a06df9ab4fa3a3
R12.1-Depot cascade10-dispatch:1004200e000000000000@aa2f21ac71705d35c42247233706549126e0b5f2bb6120dce569742396a4c1d4
R13.1-Depot cascade10-dispatch:1004200f000000000000@f8acc155e63e49d2ec1cbd587aee3e4051969bb864799b986f8071c4d7897cb2
R14.1-Depot cascade10-dispatch:10042010000000000000@bb93edab2f71f3acb2a50184f211cbe3b54b62a03ccd608b11d67ec4290f7c40
R15.1-Depot cascade10-dispatch:10042011000000000000@9219a4391e1784abe773113368b890e07d34c1019e0c80f0a8717f265dedcc49
R16.1-Depot cascade10-dispatch:10042012000000000000@f2d55008bf474c1b82aa176f0088bab02134eb4fca911a558d16031eb6e2d0ca
R01.1-Cartons cascade10-dispatch:10042003000000000000@5a8e9ecec1a53ed2b2578b0fa96c3ba3bdad3358f610ccc4e62ec435fe2c26ea
R02.1-Cartons cascade10-dispatch:10042004000000000000@7c5b36ce2ab59354f03f1caeffb47990ea474fcb4e8c9a0f8ab0258a1722b3ce
R17.1-Pallet cascade10-dispatch:10042013000000000000@38bdb8d0d9a9129dae41cec00577703a730f06f01fefd7f37e227c420bd9f987
R18.1-Pallet cascade10-dispatch:10042014000000000000@e024d7a89701a603f01843778f35dab4d9cce423ec20a963a4efa7dc14c4b2d6
R24.1-ROOT cascade10-dispatch:1004201a000000000000@4818261bcfb213d68ce8fcd521bcd40d65ec7191612ad1a77b9631d200965aae
"""
import unittest
import importlib
import cartons
import depot
import order
import pallet
import panel
import zoom


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Whole(unittest.TestCase):
    def setUp(self):
        importlib.reload(cartons)
        importlib.reload(depot)
        importlib.reload(order)
        importlib.reload(pallet)
        importlib.reload(panel)
        importlib.reload(zoom)

    def test_01(self):
        """R24.1-ROOT: places(send)(3)"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (3,)), ('int', 6))

    def test_02(self):
        """R24.1-ROOT: places(send)(4)"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (4,)), ('int', 5))

    def test_03(self):
        """R24.1-ROOT: places(send)(5)"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (5,)), ('int', 5))

    def test_04(self):
        """R07.1-Depot, R08.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R12.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: places(send)(24), then send(23), then places(send)(0), then remaining(), then send(25), then receive(25), then remaining(), then receive(24), then receive(2), then places(send)(12)"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (24,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.send, (23,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 0), 'R15.1-Depot')
        self.assertEqual(seen(depot.send, (25,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot')
        self.assertEqual(seen(depot.receive, (25,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 0), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (24,)), ('int', 24), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.receive, (2,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (12,)), ('int', 3), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')

    def test_05(self):
        """R07.1-Depot, R08.1-Depot, R09.1-Depot, R10.1-Depot, R12.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: places(send)(23), then receive(2), then remaining(), then places(send)(-1), then places(send)(2), then places(send)(0), then places(send)(24), then receive(24), then remaining(), then remaining(), then receive(23)"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,)), ('int', 1), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (2,)), ('int', 3), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 3), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (2,)), ('int', 1), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 1), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (24,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (24,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 1), 'R15.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 1), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (23,)), ('int', 24), 'R13.1-Depot R14.1-Depot')

    def test_06(self):
        """R07.1-Depot, R08.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: send(23), then places(send)(0), then receive(1), then remaining(), then send(2), then receive(0), then places(send)(25), then places(send)(0), then remaining(), then remaining(), then places(send)(1)"""
        self.assertEqual(seen(depot.send, (23,)), ('int', 1), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 1), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (1,)), ('int', 2), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 2), 'R15.1-Depot')
        self.assertEqual(seen(depot.send, (2,)), ('int', 0), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(depot.receive, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (25,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 0), 'R15.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 0), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')

    def test_07(self):
        """R07.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R12.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: receive(2), then places(send)(12), then places(send)(2), then places(send)(-1), then remaining(), then receive(1), then receive(25), then places(send)(1), then places(send)(0), then send(0)"""
        self.assertEqual(seen(depot.receive, (2,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (12,)), ('int', 3), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (2,)), ('int', 3), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 10), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (1,)), ('int', 11), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.receive, (25,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,)), ('int', 3), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 3), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.send, (0,)), ('int', 10), 'R09.1-Depot R10.1-Depot')

    def test_08(self):
        """R07.1-Depot, R08.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: receive(25), then send(-1), then places(send)(1), then send(24), then places(send)(25), then receive(1), then send(23), then receive(1), then places(send)(-1), then places(send)(1), then remaining()"""
        self.assertEqual(seen(depot.receive, (25,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(depot.send, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.send, (24,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (25,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (1,)), ('int', 24), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.send, (23,)), ('int', 1), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(depot.receive, (1,)), ('int', 2), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,)), ('int', 1), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 1), 'R15.1-Depot')

    def test_09(self):
        """R07.1-Depot, R08.1-Depot, R09.1-Depot, R10.1-Depot, R12.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: receive(23), then places(send)(23), then places(send)(25), then receive(2), then remaining(), then remaining(), then send(0), then places(send)(2), then send(23), then send(24), then places(send)(1), then places(send)(0)"""
        self.assertEqual(seen(depot.receive, (23,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,)), ('int', 1), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (25,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (2,)), ('int', 3), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 3), 'R15.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 3), 'R15.1-Depot')
        self.assertEqual(seen(depot.send, (0,)), ('int', 3), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (2,)), ('int', 1), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.send, (23,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot')
        self.assertEqual(seen(depot.send, (24,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')

    def test_10(self):
        """R07.1-Depot, R08.1-Depot, R09.1-Depot, R10.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: remaining(), then places(send)(1), then remaining(), then places(send)(25), then remaining(), then receive(1), then remaining(), then places(send)(24), then places(send)(1), then receive(24), then remaining(), then places(send)(0)"""
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 23), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (25,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 23), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (1,)), ('int', 24), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (24,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (24,)), ('int', 24), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')

    def test_11(self):
        """R07.1-Depot, R08.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: places(send)(12), then send(0), then receive(1), then send(-1), then places(send)(12), then remaining(), then places(send)(-1), then send(24), then receive(0), then remaining(), then send(24)"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (12,)), ('int', 3), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.send, (0,)), ('int', 12), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(depot.receive, (1,)), ('int', 13), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.send, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (12,)), ('int', 1), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 1), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.send, (24,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot')
        self.assertEqual(seen(depot.receive, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 1), 'R15.1-Depot')
        self.assertEqual(seen(depot.send, (24,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot')

    def test_12(self):
        """R07.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R12.1-Depot, R13.1-Depot, R14.1-Depot, R18.1-Pallet, R24.1-ROOT: receive(24), then places(send)(1), then send(0), then places(send)(23), then places(send)(0), then receive(0), then receive(24), then places(send)(1), then places(send)(25), then send(-1), then places(send)(1)"""
        self.assertEqual(seen(depot.receive, (24,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.send, (0,)), ('int', 23), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(depot.receive, (24,)), ('int', 24), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (25,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.send, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')

    def test_13(self):
        """R07.1-Depot, R08.1-Depot, R09.1-Depot, R10.1-Depot, R12.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: receive(24), then places(send)(2), then places(send)(0), then receive(1), then places(send)(0), then remaining(), then places(send)(23), then places(send)(23), then send(25), then remaining(), then receive(24)"""
        self.assertEqual(seen(depot.receive, (24,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (2,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (1,)), ('int', 23), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 23), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.send, (25,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 0), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (24,)), ('int', 24), 'R13.1-Depot R14.1-Depot')

    def test_14(self):
        """R08.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R12.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: places(send)(24), then receive(24), then send(1), then receive(12), then places(send)(0), then receive(0), then remaining(), then remaining(), then send(0), then places(send)(24)"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (24,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (24,)), ('int', 24), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.send, (1,)), ('int', 23), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(depot.receive, (12,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 23), 'R15.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 23), 'R15.1-Depot')
        self.assertEqual(seen(depot.send, (0,)), ('int', 23), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (24,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')

    def test_15(self):
        """R08.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: receive(0), then send(23), then places(send)(23), then receive(23), then remaining(), then places(send)(0), then places(send)(1), then remaining()"""
        self.assertEqual(seen(depot.receive, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(depot.send, (23,)), ('int', 1), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (23,)), ('int', 24), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 23), 'R15.1-Depot')

    def test_16(self):
        """R08.1-Depot, R09.1-Depot, R10.1-Depot, R12.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: places(send)(12), then send(23), then places(send)(12), then places(send)(0), then remaining(), then receive(2), then receive(2), then receive(24), then receive(1), then send(1)"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (12,)), ('int', 3), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.send, (23,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (12,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 0), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (2,)), ('int', 2), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.receive, (2,)), ('int', 4), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.receive, (24,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(depot.receive, (1,)), ('int', 5), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.send, (1,)), ('int', 4), 'R09.1-Depot R10.1-Depot')

    def test_17(self):
        """R09.1-Depot, R10.1-Depot, R11.1-Depot, R12.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: receive(1), then remaining(), then places(send)(12), then receive(25), then send(2), then receive(12), then receive(2), then places(send)(24), then remaining(), then receive(23)"""
        self.assertEqual(seen(depot.receive, (1,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (12,)), ('int', 3), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (25,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(depot.send, (2,)), ('int', 10), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(depot.receive, (12,)), ('int', 22), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.receive, (2,)), ('int', 24), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (24,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 0), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (23,)), ('int', 23), 'R13.1-Depot R14.1-Depot')

    def test_18(self):
        """R07.1-Depot, R08.1-Depot, R09.1-Depot, R10.1-Depot, R12.1-Depot, R15.1-Depot, R24.1-ROOT: receive(12), then remaining(), then send(2), then send(23), then remaining(), then places(send)(-1), then send(1)"""
        self.assertEqual(seen(depot.receive, (12,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(depot.send, (2,)), ('int', 22), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(depot.send, (23,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 22), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.send, (1,)), ('int', 21), 'R09.1-Depot R10.1-Depot')

    def test_19(self):
        """R09.1-Depot, R10.1-Depot, R11.1-Depot, R12.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: receive(23), then remaining(), then places(send)(0), then receive(0), then places(send)(0), then remaining(), then places(send)(23), then send(0)"""
        self.assertEqual(seen(depot.receive, (23,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,)), ('int', 1), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.send, (0,)), ('int', 1), 'R09.1-Depot R10.1-Depot')

    def test_20(self):
        """R08.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: remaining(), then send(12), then send(12), then places(send)(23), then receive(12), then places(send)(23), then receive(25), then places(send)(12), then remaining()"""
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(depot.send, (12,)), ('int', 12), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(depot.send, (12,)), ('int', 0), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (12,)), ('int', 12), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (25,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (12,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 0), 'R15.1-Depot')

    def test_21(self):
        """R09.1-Depot, R10.1-Depot, R11.1-Depot, R12.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: places(send)(1), then places(send)(0), then remaining(), then remaining(), then remaining(), then receive(25), then receive(2), then places(send)(23), then remaining(), then remaining()"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 23), 'R15.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 23), 'R15.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 23), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (25,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(depot.receive, (2,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 0), 'R15.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 0), 'R15.1-Depot')

    def test_22(self):
        """R08.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R12.1-Depot, R18.1-Pallet, R24.1-ROOT: places(send)(2), then places(send)(23), then receive(24), then receive(0)"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (2,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (24,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(depot.receive, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')

    def test_23(self):
        """R07.1-Depot, R09.1-Depot, R10.1-Depot, R12.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: places(send)(-1), then remaining(), then receive(23), then remaining(), then places(send)(0), then remaining(), then places(send)(1), then receive(23)"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (23,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (1,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (23,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')

    def test_24(self):
        """R08.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R12.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R24.1-ROOT: send(1), then remaining(), then receive(23), then places(send)(24), then remaining(), then receive(25), then send(12), then remaining(), then remaining(), then receive(2)"""
        self.assertEqual(seen(depot.send, (1,)), ('int', 23), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 23), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (23,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (24,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 23), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (25,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')
        self.assertEqual(seen(depot.send, (12,)), ('int', 11), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 11), 'R15.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 11), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (2,)), ('int', 13), 'R13.1-Depot R14.1-Depot')

    def test_25(self):
        """R08.1-Depot, R09.1-Depot, R10.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: remaining(), then places(send)(23), then places(send)(23), then places(send)(0)"""
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,)), ('int', 1), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (0,)), ('int', 1), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')

    def test_26(self):
        """R07.1-Depot, R09.1-Depot, R10.1-Depot, R11.1-Depot, R12.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: places(send)(2), then remaining(), then receive(24), then places(send)(2), then places(send)(25), then receive(-1)"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (2,)), ('int', 6), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(depot.remaining, ()), ('int', 22), 'R15.1-Depot')
        self.assertEqual(seen(depot.receive, (24,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (2,)), ('int', 5), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (25,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R11.1-Depot')

    def test_27(self):
        """R07.1-Depot, R08.1-Depot, R09.1-Depot, R10.1-Depot, R12.1-Depot, R13.1-Depot, R14.1-Depot, R15.1-Depot, R18.1-Pallet, R24.1-ROOT: places(send)(-1), then places(send)(-1), then receive(1), then send(1), then places(send)(24), then places(send)(23), then places(send)(23), then receive(24), then remaining()"""
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R07.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (1,), 'OverflowError'), ('refuses', 'OverflowError'), 'R12.1-Depot')
        self.assertEqual(seen(depot.send, (1,)), ('int', 23), 'R09.1-Depot R10.1-Depot')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (24,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,)), ('int', 0), 'R09.1-Depot R10.1-Depot R18.1-Pallet R24.1-ROOT')
        self.assertEqual(seen(lambda *a: pallet.places(depot.send(*a)), (23,), 'PermissionError'), ('refuses', 'PermissionError'), 'R08.1-Depot R24.1-ROOT')
        self.assertEqual(seen(depot.receive, (24,)), ('int', 24), 'R13.1-Depot R14.1-Depot')
        self.assertEqual(seen(depot.remaining, ()), ('int', 24), 'R15.1-Depot')
