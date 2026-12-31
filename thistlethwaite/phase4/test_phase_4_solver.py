import unittest

from constants.move import Move
from cubie.cubie_move_applier import CubieMoveApplier
from cubie.test_cubie_util import TestCubieUtil
from thistlethwaite.heuristic import Heuristic
from thistlethwaite.phase1.phase1 import Phase1
from thistlethwaite.phase2.phase2 import Phase2
from thistlethwaite.phase3.phase3 import Phase3
from thistlethwaite.phase4.phase4 import Phase4
from thistlethwaite.phase_solver import PhaseSolver


class TestPhase4Solver(unittest.TestCase):

    def test_phase_4_goal_is_true_for_solved_cube(self):
        cubie = TestCubieUtil.solved_cubie()
        solved = Phase4().solved(cubie)
        self.assertEqual(solved, True)

    def test_phase_4_goal_is_false_for_unsolved_cube(self):
        cubie = ([(2, 0), (3, 0), (7, 0), (4, 0), (1, 0), (5, 0), (6, 0), (0, 0)], [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0), (9, 0), (10, 0), (11, 0)])
        solved = Phase4().solved(cubie)
        self.assertEqual(solved, False)

    def test_phase4_solved_cube(self):
        cubie = TestCubieUtil.solved_cubie()

        solver = PhaseSolver(Phase4())
        solution = solver.solve(cubie)

        self.assertEqual(solution, [])

    def test_phase4_single_B2(self):
        cubie = TestCubieUtil.solved_cubie()
        cubie = CubieMoveApplier.apply(cubie, Move.B2)

        solver = PhaseSolver(Phase4())
        solution = solver.solve(cubie)

        self.assertIsNotNone(solution)
        self.assertLessEqual(len(solution), 1)

    def test_solution_actually_solves_phase4(self):
        phase4 = Phase4(Heuristic().phase_4_heuristic)
        for scramble_len in range(1, 1000):
            cubie = TestCubieUtil.scrambled_cubie(phase4.allowed_moves, scramble_len)

            solver = PhaseSolver(phase4)
            solution = solver.solve(cubie)

            self.assertIsNotNone(solution)

            cubie = CubieMoveApplier.apply_many(cubie, solution)

            self.assertEqual(phase4.solved(cubie), True)


    def test_phase4_moves_preserve_phase3_invariants(self):
        # START FROM A RANDOM G-3 STATE
        cubie = TestCubieUtil.scrambled_cubie(Phase4().allowed_moves, 100)

        # sanity check
        self.assertEqual(Phase1().solved(cubie), True)
        self.assertEqual(Phase2().solved(cubie), True)
        self.assertEqual(Phase3().solved(cubie), True)

        # apply random phase-4 moves
        for move in TestCubieUtil.random_moves(Phase4().allowed_moves, 1000):
            cubie = CubieMoveApplier.apply(cubie, move)
            # invariants must hold
            self.assertEqual(Phase1().solved(cubie), True)
            self.assertEqual(Phase2().solved(cubie), True)
            self.assertEqual(Phase3().solved(cubie), True)


if __name__ == '__main__':
    unittest.main()
