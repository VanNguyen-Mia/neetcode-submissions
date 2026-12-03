class Solution:
    def arrangeCoins(self, n: int) -> int:
        row = 0
        coin = 0
        while True:
            if (n - coin) < 0:
                break
            row += 1
            coin += row

        return row-1