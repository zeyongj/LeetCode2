class Solution:
    def bestHand(self, ranks: List[int], suits: List[str]) -> str:
        x = {}
        y = {}
        n = len(suits)
        for i in range(n):
            x[suits[i]] = x.get(suits[i], 0) + 1
            y[ranks[i]] = y.get(ranks[i], 0) + 1
        if len(x) == 1:
            return "Flush"
        mx2 = 0
        for c in y.values():
            mx2 = max(mx2, c)
        if mx2 >= 3:
            return "Three of a Kind"
        if mx2 == 2:
            return "Pair"
        return "High Card"