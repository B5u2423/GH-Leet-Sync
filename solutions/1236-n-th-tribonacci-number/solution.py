class Solution:
    # time O(n) :: space O(n)
    def tribonacci(self, n: int) -> int:
        nums = [0, 1, 1]
        for i in range(3,n + 1):
            nums.append(nums[i-1] + nums[i-2] + nums[i-3])
        return nums[n]
