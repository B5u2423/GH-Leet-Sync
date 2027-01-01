class Solution:
    # time O(n + m) :: space O(u)
    # u = # uniques of both list
    # more pythonic with set difference
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        s1 = set(nums1)
        s2 = set(nums2)

        return [list(s1 - s2), list(s2 - s1)]

