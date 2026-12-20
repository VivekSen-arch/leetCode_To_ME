class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        n = len(nums)
        for i in range(n):
            maxi = float('-inf')
            mini = float('inf')
            for j in range(i, n):
                maxi = max(maxi, nums[j])
                mini = min(mini, nums[j])
                total += maxi - mini
        return total