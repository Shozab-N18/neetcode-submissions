class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        zero, one = 0, 0
        res = 0

        diff_index = {} # diff -> ending index of sub

        for i, n in enumerate(nums):
            if n == 0:
                zero += 1
            else:
                one += 1
            
            diff = one - zero 
            if diff not in diff_index:
                diff_index[diff] = i
            
            if one == zero:
                res = one + zero
            else:
                idx = diff_index[diff]
                res = max(res, i - idx)

        return res