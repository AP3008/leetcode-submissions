class Solution:
    def trafficSignal(self, timer: int) -> str:
        match timer:
            case x if x == 0: return "Green"
            case x if x == 30: return "Orange"
            case x if 30 < x <= 90: return "Red"
            case _:
                return "Invalid"
