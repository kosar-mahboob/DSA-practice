class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
 
        n = len(nums)
        inc = [1] * n
        dec = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                inc[i] = inc[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                dec[i] = dec[i + 1] + 1

        ans = max(inc)

        for i in range(n):
            left = inc[i - 1] if i > 0 else 0
            right = dec[i + 1] if i < n - 1 else 0

            if i > 0 and i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, left + 1 + right)
                else:
                    ans = max(ans, max(left, right) + 1)
            else:
                ans = max(ans, left + right + 1)

        return ans