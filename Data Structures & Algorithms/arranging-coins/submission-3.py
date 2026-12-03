class Solution:
    def arrangeCoins(self, n: int) -> int:
        l = 1
        r = n
        res = 0

        while r >= l:
            mid = (r + l) // 2
            coins = mid * (mid + 1) // 2
            if coins > n:
                r = mid - 1
            else:
                l = mid + 1
                res = max(res, mid)
        return res


# Approach 1:
        # row = 0
        # coin = 0
        # while True:
        #     if (n - coin) < 0:
        #         break
        #     row += 1
        #     coin += row
        # return row-1