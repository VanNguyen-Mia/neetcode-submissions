class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        # Approach 2: brute force: O(n)
        for n in range(num//2 + 2):
            if n**2 == num:
                return True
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