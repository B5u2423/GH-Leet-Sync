# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:


class Solution:
    # time: O(n.logn) :: space: O(1)
    def guessNumber(self, n: int) -> int:
        l = 1
        r = n
        mid = l + (r - l) // 2
        my_guess = guess(mid)
        while my_guess != 0 and l < r:
            if my_guess == 1:
                l = mid + 1
            else:
                r = mid - 1
            mid = l + (r - l) // 2
            my_guess = guess(mid)

        return mid

