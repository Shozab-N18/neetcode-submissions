class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        S = sum(nums)
    
        def dfs(i, currSum):
            if i >= len(nums):
                return currSum * 2 == S
            
            addToSet1 = dfs(i + 1, currSum + nums[i])
            skipAddToSet1 = dfs(i + 1, currSum) # Implicit Set 2 addition
            return addToSet1 or skipAddToSet1
        return dfs(0, 0)