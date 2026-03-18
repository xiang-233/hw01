def solve_n_queens(n=8):
    """解决N皇后问题，返回全部解，每个解是一个长度为n的元组，表示各行皇后所在列"""
    solutions = []
    def backtrack(row, cols, diag1, diag2, state):
        if row == n:
            solutions.append(tuple(state))
            return
        for col in range(n):
            if col in cols or (row + col) in diag1 or (row - col) in diag2:
                continue
            backtrack(row + 1,
                      cols | {col},
                      diag1 | {row + col},
                      diag2 | {row - col},
                      state + [col])
    backtrack(0, set(), set(), set(), [])
    return solutions

if __name__ == "__main__":
    solutions = solve_n_queens()
    print(f"八皇后总解数：{len(solutions)}")
    # 展示部分结果
    for sol in solutions[:3]:
        print(sol)