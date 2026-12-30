class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # init
        total = sum(nums[:k])
        max_total = total
        # sliding
        for idx in range(k, len(nums)):
            total += nums[idx] - nums[idx - k]
            max_total = max(total, max_total)
        return max_total / k

