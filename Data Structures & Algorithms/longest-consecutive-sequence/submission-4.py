class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for n in nums:
            if not (n - 1) in numSet:
                # Beginning of a seq
                length = 1
                while n + length in numSet:
                    length += 1
                longest = max(longest, length)
        return longest