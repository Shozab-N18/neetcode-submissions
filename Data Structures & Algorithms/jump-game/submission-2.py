class Solution:
    def canJump(self, nums: List[int]) -> bool:
        memo = {}
        n = len(nums)
        
        def dfs(i):
            if i == n - 1:
                return True
            
            if i >= n:
                return False
            
            if i in memo:
                return memo[i]
            
            for j in range(i + 1, min(i + nums[i] + 1, n)):
                if dfs(j):
                    memo[i] = True
                    return True
            
            memo[i] = False
            return False
        return dfs(0)
