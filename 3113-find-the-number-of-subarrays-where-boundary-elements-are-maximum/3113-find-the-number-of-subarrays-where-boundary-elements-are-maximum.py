class Solution:
    def prevGreater(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [-1] * n
        s = []
        for i in range(n - 1, -1, -1):
            while s and nums[i] > nums[s[-1]]:
                result[s[-1]] = i
                s.pop()
            s.append(i)
        return result
    
    def numberOfSubarrays(self, nums: List[int]) -> int:
        n, result = len(nums), 0
        pGreater = self.prevGreater(nums)
        indices = {}
        for i in range(n):
            if nums[i] not in indices:
                indices[nums[i]] = []
            indices[nums[i]].append(i)
            result += len(indices[nums[i]]) - bisect_right(indices[nums[i]], pGreater[i])
        return result