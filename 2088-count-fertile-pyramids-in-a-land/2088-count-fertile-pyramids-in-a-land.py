class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(g: List[List[int]]) -> int:
            dp = [[0] * n for _ in range(m)]
            total = 0
            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if g[i][j] == 1:
                        if i == m - 1 or j == 0 or j == n - 1:
                            dp[i][j] = 1
                        else:
                            dp[i][j] = 1 + min(dp[i+1][j-1], dp[i+1][j], dp[i+1][j+1])
                        total += dp[i][j] - 1
            return total

        res = count(grid)
        grid.reverse()
        res += count(grid)
        return res