class Solution:
    def minCost(self, A: list[int], queries: list[list[int]]) -> list[int]:
        n = len(A)
        v1 = [0] * n
        v2 = [0] * n
        for i in range(n - 1):
            if i == 0 or A[i] - A[i - 1] > A[i + 1] - A[i]:
                v1[i + 1] = v1[i] + 1
            else:
                v1[i + 1] = v1[i] + A[i + 1] - A[i]
        for i in range(1, n):
            if i == n - 1 or A[i] - A[i - 1] <= A[i + 1] - A[i]:
                v2[i] = v2[i - 1] + 1
            else:
                v2[i] = v2[i - 1] + A[i] - A[i - 1]
        res = []
        for l, r in queries:
            if l < r:
                res.append(v1[r] - v1[l])
            else:
                res.append(v2[l] - v2[r])
        return res