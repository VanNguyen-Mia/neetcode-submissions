class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        L = 1
        R = num
        while L <= R:
            mid = (L + R) // 2
            square = mid ** 2
            if square > num:
                R = mid - 1
            elif square < num:
                L = mid + 1
            else:
                return True
        return False 