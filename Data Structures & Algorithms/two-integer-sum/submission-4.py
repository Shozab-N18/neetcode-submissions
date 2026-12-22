class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        counterMap = {}

        for i, num in enumerate(nums):
            if num in counterMap:
                return [counterMap.get(num), i]
            else:
                counterMap[target - num] = i
        
        return []