class Solution:
    def arrangeCoins(self, n: int) -> int:
        L = 1
        R = n
        res = 0 
        while L <= R:
            rows = (L + R) // 2 # as rows should be within range (L, R)
            coins_needed = (rows*(rows+1))//2
            if n < coins_needed:
                R = rows - 1
            else: 
                L = rows + 1
                res = max(res, rows)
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