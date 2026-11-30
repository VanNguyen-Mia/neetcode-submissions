class Solution:
    def arraysIntersection(self, arr1: List[int], arr2: List[int], arr3: List[int]) -> List[int]:
        res = []
        for num in arr1:
            if (num in arr2) and (num in arr3):
                res.append(num)
        return res


# Approach 1:
        # counts = {}
        # arr = arr1 + arr2 + arr3
        # for num in arr:
        #     if num not in counts.keys():
        #         counts[num] = 1
        #     else:
        #         counts[num] += 1
        # res = []
        # for key, value in counts.items():
        #     if value == 3:
        #         res.append(key)
        # res.sort()
        # return res