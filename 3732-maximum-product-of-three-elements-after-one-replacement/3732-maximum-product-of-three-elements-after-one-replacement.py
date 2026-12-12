class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        nums.sort()
        
        if n == 3:
            best = -float('inf')
            for v in (100000, -100000):
                for i in range(3):
                    prod = v
                    for j in range(3):
                        if i != j:
                            prod *= nums[j]
                    best = max(best, prod)
            return best
        else:
            best = max(
                nums[-1] * nums[-2] * nums[-3],
                nums[0] * nums[1] * nums[-1]
            )
            max2 = max(nums[-1] * nums[-2], nums[0] * nums[1])
            min2 = min(nums[-1] * nums[-2], nums[0] * nums[1], nums[0] * nums[-1])
            
            best = max(best, max2 * 100000, min2 * -100000)
            return best