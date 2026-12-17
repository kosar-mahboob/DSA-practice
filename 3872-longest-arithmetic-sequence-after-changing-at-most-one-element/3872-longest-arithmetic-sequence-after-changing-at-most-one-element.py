class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        inc = [1] * n
        inc[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                inc[i] = inc[i-1] + 1
            else:
                inc[i] = 2
        dec = [1] * n
        dec[n-2] = 2
        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                dec[i] = dec[i+1] + 1
            else:
                dec[i] = 2
        ans = max(inc)
        for k in range(n):
            if k == 0:
                ans = max(ans, dec[1] + 1)
            elif k == n - 1:
                ans = max(ans, inc[n-2] + 1)
            else:
                L, R = inc[k-1], dec[k+1]
                dL = (nums[k-1] - nums[k-2]) if L >= 2 else None
                dR = (nums[k+2] - nums[k+1]) if R >= 2 else None
                gap = nums[k+1] - nums[k-1]
                if dL is not None and dR is not None:
                    if dL == dR and gap == 2 * dL:
                        ans = max(ans, L + R + 1)
                    else:
                        ans = max(ans, L + 1, R + 1)
                        if gap == 2 * dL:
                            ans = max(ans, L + 2)
                        if gap == 2 * dR:
                            ans = max(ans, R + 2)
                elif dL is not None:
                    ans = max(ans, L + 1)
                    if gap == 2 * dL:
                        ans = max(ans, L + 2)
                elif dR is not None:
                    ans = max(ans, R + 1)
                    if gap == 2 * dR:
                        ans = max(ans, R + 2)
                else:
                    ans = max(ans, 3 if gap % 2 == 0 else 2)
        return min(ans, n)