class Solution:
    # time O(n) :: space O(1)
    def singleNumber(self, nums: list[int]) -> int:
        res = nums[0]
        for n in nums[1:]:
            res ^= n
        return res
