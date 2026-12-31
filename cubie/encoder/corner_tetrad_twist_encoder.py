from constants.cubie import Cubie
from constants.move import Move
from cubie.cubie_move_applier import CubieMoveApplier


def _half_turn_tetrad_swap_map() -> dict[tuple[int, int], tuple[int, int]]:
    """
    key: the 2 swapped tetrad A corners of a half turn
    value: the 2 swapped tetrad B corners of the same half turn
    """
    swaps = {}
    for move in (Move.U2, Move.D2, Move.R2, Move.L2, Move.F2, Move.B2):
        corners = CubieMoveApplier.apply(Cubie.SOLVED, move)[0]
        moved = [c for i, (c, _) in enumerate(corners) if c != Cubie.SOLVED[0][i][0]]
        tetrad_a = sorted(c for c in moved if c in Cubie.CORNER_TETRAD_A)
        tetrad_b = sorted(c for c in moved if c in Cubie.CORNER_TETRAD_B)
        swaps[(tetrad_a[0], tetrad_a[1])] = (tetrad_b[0], tetrad_b[1])
    return swaps

class CornerTetradTwistEncoder:
    """
    Encodes twist of the corner tetrads against each other. Ignores corner orientation and Edges.
    Assumes corners are in their correct tetrads, and permutation parity is even.
    Given above the encoder returns 0 for all twists that are solvable by half turns.
    Works by ordering tetrad a using half turns, applying the same moves to tetrad b using a precomputed swap map.
    Then bring tetrad b corner 0 (URL) to its position in tetrad b, without disturbing tetrad a by using double swaps.
    Then the twist can be read in the second tetrad b position, there are 3 possible outcomes:
    0123 -> twist = 0
        (tetrad twist allows solving both tetrads with half turns, we actually did it)
    0231 -> twist = 1
    0312 -> twist = 2
        (both 1 and 2 mean that once tetrad a is solved, tetrad b cant be solved without disturbing tetrad a in half turns only,
        the reason being corner URL is already in place, but the three remaining cant be ordered with half turns without disturbing tetrad a)
    what about 0132, 0213 and 0312 outcomes? assuming there is even permutation parity these cannot occur.
    in practice this encoder also needs to encode odd permutation parity cubes, but it's fine because even if 0132 would map to twist 0,
    the combined Phase3 encoder will force non-zero results for any odd permutation parity cubes anyway.
    """


    _HALF_TURN_TETRAD_SWAP_MAP = _half_turn_tetrad_swap_map()

    @staticmethod
    def _swap_corners_in_tetrad(labels: list[int], x: int, y: int) -> list[int]:
        return [y if label == x else x if label == y else label for label in labels]

    @staticmethod
    def encode_corners(corners: list[tuple[int, int]]) -> int:
        """
        corners: [(cubie_id, orientation), ...] length 8
        gives int [0-2]. ignores corner orientations.
        """

        # get corner positions in each tetrad
        tetrad_a = [c for c, _ in corners if c in Cubie.CORNER_TETRAD_A]
        tetrad_b = [c for c, _ in corners if c in Cubie.CORNER_TETRAD_B]

        # order tetrad a, transform tetrad b accordingly
        for i in range(4):
            actual_corner = tetrad_a[i]
            correct_corner = Cubie.CORNER_TETRAD_A[i]
            if actual_corner != correct_corner:
                swap_corners_b = CornerTetradTwistEncoder._HALF_TURN_TETRAD_SWAP_MAP[(min(actual_corner, correct_corner), max(actual_corner, correct_corner))]
                tetrad_a = CornerTetradTwistEncoder._swap_corners_in_tetrad(tetrad_a, actual_corner, correct_corner)
                tetrad_b = CornerTetradTwistEncoder._swap_corners_in_tetrad(tetrad_b, swap_corners_b[0], swap_corners_b[1])

        # move URL to correct place in tetrad b using double swap, keeping tetrad a intact
        first_corner_in_tetrad_b = tetrad_b[0]
        if first_corner_in_tetrad_b != Cubie.CORNER_URL:
            other_1, other_2 = [other for other in (Cubie.CORNER_UBR, Cubie.CORNER_DFR, Cubie.CORNER_DBL) if other != first_corner_in_tetrad_b]
            tetrad_b = CornerTetradTwistEncoder._swap_corners_in_tetrad(tetrad_b, Cubie.CORNER_URL, first_corner_in_tetrad_b)
            tetrad_b = CornerTetradTwistEncoder._swap_corners_in_tetrad(tetrad_b, other_1, other_2)

        # read the resulting corner tetrad b configuration
        return Cubie.CORNER_TETRAD_B.index(tetrad_b[1]) - 1

    @staticmethod
    def encode_cubie(cubie: tuple[list[tuple[int, int]], list[tuple[int, int]]]) -> int:
        return CornerTetradTwistEncoder.encode_corners(cubie[0])