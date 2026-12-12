from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        M = 100_000
        max1 = 0  # Largest |nums[i]|
        max2 = 0  # Second-largest |nums[i]|

        for x in nums:
            val = abs(x)
            if val >= max1:
                max2 = max1
                max1 = val
            elif val > max2:
                max2 = val

        return M * max1 * max2