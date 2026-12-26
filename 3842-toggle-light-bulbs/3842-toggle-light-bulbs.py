class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hm = {}
        for b in bulbs:
            if b in hm:
                del hm[b]
            else:
                hm[b] = True
        return sorted(list(hm.keys()))
        