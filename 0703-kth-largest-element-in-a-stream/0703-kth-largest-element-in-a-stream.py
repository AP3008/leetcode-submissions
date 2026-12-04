class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.nums = nums
        heapq.heapify(self.nums)
        # Since we never need any number larger than kth value, we can pop all values smaller than the kth value added. 
        while len(self.nums) > k:
            heapq.heappop(self.nums)

    def add(self, val: int) -> int:
        # We add the element to the heap
        heapq.heappush(self.nums, val)
        # if we have a heap that is now greater than k, the kth largest value will not be at the top of the heap, so we can pop it off. 
        if len(self.nums)>self.k:
            heapq.heappop(self.nums)
        # The value at the top of the list will always be the kth largest i.e the smallest of k values. 
        return self.nums[0]


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)