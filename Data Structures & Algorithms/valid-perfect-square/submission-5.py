class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        # Approach 2: brute force: O(n)
        for n in range(1, num + 1):
            if n**2 == num:
                return True
            if n**2 > num:
                return False

# Approach 1: Binary search: O(logn)
        # L = 1
        # R = num
        # while L <= R:
        #     mid = (L + R) // 2
        #     square = mid ** 2
        #     if square > num:
        #         R = mid - 1
        #     elif square < num:
        #         L = mid + 1
        #     else:
        #         return True
        # return False 