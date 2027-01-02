class Solution:
    def secondHighest(self, s: str) -> int:
        # You only need to keep track of the largest two, we can use a heap for push and pop in O(1) and O(n) sorting. 
        # Needs to be a max heap, so we use * negative values. 
        # For a simple solution we don't need to pop and we can use a seen set, so we don't count dupes in O(1) checks. This is not space optimized so we have O(n) time and O(n) space


        maxHeap = []
        heapq.heapify(maxHeap)
        seen = set()
        for c in s:
            if c.isdigit():
                c = int(c)
                if c in seen: continue 
                print(c)
                seen.add(c)
                heapq.heappush(maxHeap, c*-1)
        if len(maxHeap) <= 1: return -1 
        heapq.heappop(maxHeap)
        return heapq.heappop(maxHeap)*-1

                