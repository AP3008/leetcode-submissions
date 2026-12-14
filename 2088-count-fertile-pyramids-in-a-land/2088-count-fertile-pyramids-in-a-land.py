
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        # Not my own solution
        def count(G):
            ans, prev = 0, [0] * len(G[0])
            for r in G:
                curr = r[:]
                for c in range(1,len(r)-1):
                    if r[c]:
                        above = min(prev[c-1],prev[c],prev[c+1])
                        curr[c] += above
                        ans += above
                prev = curr
            return ans
        return count(grid)+count(grid[::-1])
