class Solution:
    # time O(n.logn) :: space O(1) (exclude output space)
    def countBits(self, n: int) -> list[int]:
        res = []
        for i in range(n+1):
            count = 0
            while i > 0:
                if i & 1:
                    count += 1
                i >>= 1
            res.append(count)
        return res
