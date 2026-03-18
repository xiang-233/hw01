import unittest
from src.queens import solve_n_queens

class TestQueensSolver(unittest.TestCase):
    def test_solution_count(self):
        """测试八皇后解的数量（应该是92个）"""
        solutions = solve_n_queens(8)
        self.assertEqual(len(solutions), 92)

    def test_no_conflict(self):
        """所有解都应无冲突"""
        solutions = solve_n_queens(8)
        for sol in solutions:
            # 检查列唯一
            self.assertEqual(len(set(sol)), 8)
            # 检查斜线唯一
            self.assertEqual(len(set(i + sol[i] for i in range(8))), 8)
            self.assertEqual(len(set(i - sol[i] for i in range(8))), 8)

if __name__ == '__main__':
    unittest.main()