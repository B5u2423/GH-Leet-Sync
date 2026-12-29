class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        traversed = {}
        for i,n in enumerate(nums):
            complement = target - n
            if complement in traversed:
                return [traversed[complement], i]
            traversed[n] = i
        return [0]*2 
        
