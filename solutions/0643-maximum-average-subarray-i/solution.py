class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # init
        total = 0
        for i in range(k):
            total += nums[i]
        max_total = total
        idx = k
        # sliding
        while idx < len(nums):
            total = total - nums[idx - k] + nums[idx]
            if total > max_total:
                max_total = total
            idx += 1
        return max_total / k

