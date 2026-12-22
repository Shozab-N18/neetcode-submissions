class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums)
        curMax, curMin = 1, 1

        for n in nums:
            if n == 0:
                curMax, curMin = 1, 1
            else:
                candidates = (
                    n,
                    n * curMax,
                    n * curMin
                )
                curMax, curMin = max(candidates), min(candidates)
                res = max(res, curMax)
        return res