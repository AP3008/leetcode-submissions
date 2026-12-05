class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # use a min heap and remove when we have more than k elements 
        heapq.heapify(nums)
        while len(nums) > k:
            heapq.heappop(nums) 
        return nums[0]