from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):
            if diff > 999 * (m - j):
                return False
            if -diff > 999 * (n - i):
                return False

            if i == n and j == m:
                return diff == 0

            if i < n and s1[i].isdigit():
                num = 0
                k = i
                while k < n and s1[k].isdigit() and k - i < 3:
                    num = num * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + num):
                        return True
                return False

            if j < m and s2[j].isdigit():
                num = 0
                k = j
                while k < m and s2[k].isdigit() and k - j < 3:
                    num = num * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - num):
                        return True
                return False

            if i == n:
                if diff > 0:
                    return dfs(i, j + 1, diff - 1)
                return False

            if j == m:
                if diff < 0:
                    return dfs(i + 1, j, diff + 1)
                return False

            if diff == 0:
                return s1[i] == s2[j] and dfs(i + 1, j + 1, 0)
            elif diff > 0:
                return dfs(i, j + 1, diff - 1)
            else:
                return dfs(i + 1, j, diff + 1)

        return dfs(0, 0, 0)