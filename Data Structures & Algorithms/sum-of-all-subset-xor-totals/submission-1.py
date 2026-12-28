class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        # Approach 2:
        def dfs(index, cur_xor):
            if index == len(nums):
                return cur_xor

            include = dfs(index + 1, cur_xor ^ nums[index])
            exclude = dfs(index + 1, cur_xor)
            return include + exclude

        total_xor = dfs(0, 0)
        return total_xor


# Approach 1: 
        # res = []
        # cur = []

        # def dfs(index):
        #     if index == len(nums):
        #         res.append(cur.copy())
        #         return
                
        #     dfs(index + 1)
        #     cur.append(nums[index])

        #     dfs(index + 1)
        #     cur.pop()
        
        # dfs(0)
        # total = 0
        # for arr in res:
        #     xor_sum = 0
        #     for x in arr:
        #         xor_sum ^= x
        #     total += xor_sum
        # return total



        