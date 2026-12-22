class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        S = sum(nums)
        if S % 2 == 1:
            return False
        cache = {}
    
        def dfs(i, rem):
            if rem == 0:
                return True
            if i == len(nums) or rem < 0:
                return False
            if (i, rem) in cache:
                return cache[(i, rem)]
            
            take = dfs(i + 1, rem - nums[i])
            skip = dfs(i + 1, rem) # Implicit Set 2 addition
            cache[(i, rem)] = take or skip
            return cache[(i, rem)]
        return dfs(0, S // 2)