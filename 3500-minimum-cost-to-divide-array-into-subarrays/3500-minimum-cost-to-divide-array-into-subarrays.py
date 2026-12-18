from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_n = [0] * (n + 1)
        pref_c = [0] * (n + 1)
        for i in range(n):
            pref_n[i + 1] = pref_n[i] + nums[i]
            pref_c[i + 1] = pref_c[i] + cost[i]
        
        total_cost = pref_c[n]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for i in range(1, n + 1):
            for j in range(i):
                seg_cost = pref_c[i] - pref_c[j]
                contrib = (pref_n[i] + k) * seg_cost + k * (total_cost - pref_c[i])
                if dp[j] + contrib < dp[i]:
                    dp[i] = dp[j] + contrib
        return dp[n]