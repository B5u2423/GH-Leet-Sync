class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # init
        total = 0
        for i in range(k):
            total += nums[i]
        max_total = total
        left = 0
        right = k
        # sliding
        while right < len(nums):
            total = total - nums[left] + nums[right]
            if total > max_total:
                max_total = total 
            left += 1
            right += 1
        return max_total/k
