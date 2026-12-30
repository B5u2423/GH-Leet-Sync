class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        fast = 0
        slow = 0
        l = len(nums)
        while fast < l:
            if nums[fast] != 0:
                # swap
                nums[fast], nums[slow] = nums[slow], nums[fast]
                slow += 1
            fast += 1 
