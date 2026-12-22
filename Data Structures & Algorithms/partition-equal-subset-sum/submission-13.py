class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        S = sum(nums)
        if S % 2 == 1:
            return False
        
        memo = {}

        def dfs(i, rem):
            if rem == 0:
                return True
            
            if rem < 0 or i == len(nums):
                return False
            
            if (i, rem) in memo:
                return memo[(i, rem)]
            
            skip = dfs(i + 1, rem)
            take = dfs(i + 1, rem - nums[i])

            memo[(i, rem)] = take or skip
            return memo[(i, rem)]
        
        return dfs(0, S // 2)