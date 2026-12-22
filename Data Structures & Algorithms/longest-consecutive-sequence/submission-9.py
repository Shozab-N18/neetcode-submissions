class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        
        res = 0
        for num in numSet:
            if num - 1 not in numSet:
                val = num
                length = 1
                while val + 1 in numSet:
                    length += 1
                    val += 1
                res = max(res, length)
        return res
        