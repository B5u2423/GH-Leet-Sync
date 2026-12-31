class Solution:
    # 1D D.P.
    # time O(n) :: space O(1) (exclude output space)
    def countBits(self, n: int) -> list[int]:
        res = [0] * (n + 1)
        for i in range(1, n + 1):
            res[i] = res[i >> 1] + (i & 1)
        return res

