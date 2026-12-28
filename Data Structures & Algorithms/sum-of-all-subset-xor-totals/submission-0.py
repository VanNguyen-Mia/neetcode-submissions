class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        res = []
        cur = []

        def dfs(index):
            if index == len(nums):
                res.append(cur.copy())
                return
                
            dfs(index + 1)
            cur.append(nums[index])

            dfs(index + 1)
            cur.pop()
        
        dfs(0)
        print(res)
        total = 0
        for arr in res:
            xor_sum = 0
            for x in arr:
                xor_sum ^= x
            total += xor_sum
        return total



        