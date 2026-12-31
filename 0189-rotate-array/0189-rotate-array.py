class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
       # Get the actual number of rotations
        if k == 0:
            return

        size = len(nums)
        k = k if k <= size else k % size
        
        nums[k:], nums[:k] = nums[:size - k], nums[size - k:]