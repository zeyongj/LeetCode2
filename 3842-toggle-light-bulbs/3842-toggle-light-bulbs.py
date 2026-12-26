class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        return sorted(x for x, c in Counter(bulbs).items() if c & 1)