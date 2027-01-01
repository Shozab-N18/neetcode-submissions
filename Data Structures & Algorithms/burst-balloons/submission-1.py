class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        self.res = 0
        def dfs(numList, curr):
            if numList == []:
                self.res = max(self.res, curr)
                return
            
            for i, num in enumerate(numList):
                left = 1 if i == 0 else numList[i - 1]
                right = 1 if i == len(numList) - 1 else numList[i + 1]
                
                newList = numList.copy()
                newList.pop(i)
                dfs(newList, curr + left * numList[i] * right)

        dfs(nums, 0)
        return self.res
                