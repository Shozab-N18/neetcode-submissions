class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums.sort()

        left, right = 0, len(nums) - 1

        while left < right:
            total = nums[left] + nums[right]
            if total == target:
                return [left, right]
            elif total < target:
                left += 1
            else:
                right -= 1
        
        return []