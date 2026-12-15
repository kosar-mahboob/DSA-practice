class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        res = []
        
        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    # Find bottom-right corner of this group
                    r2, c2 = i, j
                    # find right boundary
                    while c2 + 1 < n and land[i][c2 + 1] == 1:
                        c2 += 1
                    # find bottom boundary
                    while r2 + 1 < m and land[r2 + 1][j] == 1:
                        r2 += 1
                    res.append([i, j, r2, c2])
                    # mark this group as visited by setting to 0
                    for r in range(i, r2 + 1):
                        for c in range(j, c2 + 1):
                            land[r][c] = 0
        
        return res