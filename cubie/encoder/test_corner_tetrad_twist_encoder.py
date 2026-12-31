import unittest

from constants.cubie import Cubie
from constants.move import Move
from cubie.cubie_move_applier import CubieMoveApplier
from cubie.encoder.corner_tetrad_twist_encoder import CornerTetradTwistEncoder
from cubie.test_cubie_util import TestCubieUtil


class TestCornerTetradParityEncoder(unittest.TestCase):

    def test_solved_cubie_gives_twist_0(self):
        cubie = TestCubieUtil.solved_cubie()
        self.assertEqual(CornerTetradTwistEncoder().encode_cubie(cubie), 0)

    def test_solved_cubie_plus_half_turn_moves_gives_twist_0(self):
        for move in [Move.U2, Move.D2, Move.R2, Move.L2, Move.B2, Move.F2]:
            cubie = TestCubieUtil.solved_cubie()
            cubie = CubieMoveApplier.apply(cubie, move)
            self.assertEqual(CornerTetradTwistEncoder().encode_cubie(cubie), 0)

    def test_shifted_tetrad_b_circle_by_one_gives_twist_1_when_tetrad_a_and_corner_URL_is_fixed(self):
        cubie = [(Cubie.CORNER_URF,0), # Tetrad A 0
                 (Cubie.CORNER_URL,0), # Tetrad B 0
                 (Cubie.CORNER_ULB,0), # Tetrad A 1
                 (Cubie.CORNER_DFR,0), # Tetrad B 1 - shifted by one
                 (Cubie.CORNER_DBL,0), # Tetrad B 2 - shifted by one
                 (Cubie.CORNER_DLF,0), # Tetrad A 2
                 (Cubie.CORNER_UBR,0), # Tetrad B 3 - shifted by one
                 (Cubie.CORNER_DRB,0)  # Tetrad A 3
                 ], []
        self.assertEqual(CornerTetradTwistEncoder().encode_cubie(cubie), 1)

    def test_shifted_tetrad_b_circle_by_two_gives_twist_2_when_tetrad_a_and_corner_URL_is_fixed(self):
        cubie = [(Cubie.CORNER_URF,0), # Tetrad A 0
                 (Cubie.CORNER_URL,0), # Tetrad B 0
                 (Cubie.CORNER_ULB,0), # Tetrad A 1
                 (Cubie.CORNER_DBL,0), # Tetrad B 1 - shifted by two
                 (Cubie.CORNER_UBR,0), # Tetrad B 2 - shifted by two
                 (Cubie.CORNER_DLF,0), # Tetrad A 2
                 (Cubie.CORNER_DFR,0), # Tetrad B 3 - shifted by two
                 (Cubie.CORNER_DRB,0)  # Tetrad A 3
                 ], []
        self.assertEqual(CornerTetradTwistEncoder().encode_cubie(cubie), 2)

if __name__ == "__main__":
    unittest.main()
