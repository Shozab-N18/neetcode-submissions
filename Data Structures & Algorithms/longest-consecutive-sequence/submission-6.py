class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set()

        for num in nums:
            numSet.add(num)
        
        res = 0
        length = 0
        for i in range(len(nums)):
            if i in numSet:
                length += 1
            else:
                res = max(length, res)
                length = 0
        return max(res, length)
        