class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        # We can make stones a maxHeap, Then combine the top two stones together, and heapq.heappush(res) of the two stones, and continue doing this until the not len(stones) <= 1, at which point we return the top value. 

        stones = [-x for x in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            stone1 = -heapq.heappop(stones)
            stone2 = -heapq.heappop(stones)
            comb = stone1 - stone2
            if comb == 0: continue
            heapq.heappush(stones,-comb)
        return -stones[0] if stones else 0 

