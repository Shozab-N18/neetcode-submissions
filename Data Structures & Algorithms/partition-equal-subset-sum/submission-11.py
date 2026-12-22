class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        S = sum(nums)
        if S % 2:
            return False
        
        target = S // 2
        
        memo = {}
        def dfs(i, rem):
            if rem == 0:
                return True
            if i == len(nums) or rem < 0:
                return False
            
            if (i, rem) in memo:
                return memo[(i, rem)]
            
            take = dfs(i + 1, rem - nums[i])
            skip = dfs(i + 1, rem)

            memo[(i, rem)] = take or skip
            return memo[(i, rem)]
        return dfs(0, target)
