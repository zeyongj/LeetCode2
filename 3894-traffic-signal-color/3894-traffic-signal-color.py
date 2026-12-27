class Solution:
    def trafficSignal(self, t: int) -> str:
        return ["Invalid", "Green", "Orange", "Red"][(t == 0) + 2 * (t == 30) + 3 * (30 < t) * (t <= 90)]