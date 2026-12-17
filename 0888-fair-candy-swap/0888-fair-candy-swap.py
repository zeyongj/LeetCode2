class Solution:
    def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> list[int]:
        dif = (sum(aliceSizes) - sum(bobSizes)) / 2
        A = set(aliceSizes)
        for b in set(bobSizes):
            if dif + b in aliceSizes:
                return [dif + b, b]