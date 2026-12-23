class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(nums)):
            val = target - nums[i]
            if val in seen:
                return [seen[val], i]
            seen[nums[i]] = i
        return -1 