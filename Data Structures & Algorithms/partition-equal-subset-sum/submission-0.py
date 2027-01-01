class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        subset1, subset2 = set(), set()

        def dfs(i):
            if i == len(nums):
                return sum(subset1) == sum(subset2)
            n = nums[i]

            subset1.add(n)
            if dfs(i + 1):
                return True
            subset1.remove(n)

            subset2.add(n)
            if dfs(i + 1):
                return True
            subset2.remove(n)
            return False
        return dfs(0)