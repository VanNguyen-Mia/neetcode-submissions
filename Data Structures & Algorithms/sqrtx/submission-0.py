class Solution:
    def mySqrt(self, x: int) -> int:
        L = 0
        R = x
        res = 0
        while L <= R:
            mid = (L + R) // 2
            square = mid * mid
            if square > x:
                R = mid - 1
            else:
                L = mid + 1
                res = max(res, mid)
        return res