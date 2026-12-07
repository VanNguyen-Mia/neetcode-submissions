class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        num_set = set(nums)
        n = len(nums)
        for i in range(n + 1):
            if i not in num_set:
                return i

# Approach 2: O(n)
        # sum1 = sum2 = 0 
        # has_zero = False
        # for i in range(len(nums)):
        #     sum1 += i 
        #     sum2 += nums[i]
        #     if nums[i] == 0:
        #         has_zero = True
        # if has_zero and sum1 == sum2:
        #     return i+1
        # else:
        #     sum1 += i+1
        #     return (sum1 - sum2)
        


# Approach 1: O(nlogn)
        # nums.sort()
        # for i in range(len(nums) + 1):
        #     if i > len(nums) - 1:
        #         return i
        #     if nums[i] != i:
        #         return i