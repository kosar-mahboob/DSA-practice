class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        
        # Mark illuminated positions using difference array
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1
        
        lit = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            lit[i] = cur > 0
        
        # Greedy: scan left to right. When we find an unlit position,
        # install a bulb at i + 1 (covers i, i+1, i+2), which is farthest right.
        ans = 0
        i = 0
        while i < n:
            if not lit[i]:
                # Place bulb at min(i + 1, n - 1)
                pos = min(i + 1, n - 1)
                for j in range(max(0, pos - 1), min(n, pos + 2)):
                    lit[j] = True
                ans += 1
            i += 1
        
        return ans