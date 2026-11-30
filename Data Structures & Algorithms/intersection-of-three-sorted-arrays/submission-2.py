class Solution:
    def arraysIntersection(self, arr1: List[int], arr2: List[int], arr3: List[int]) -> List[int]:
        i = j = k = 0
        result = []
        while i < len(arr1) and j < len(arr2) and k < len(arr3):
            if arr1[i] == arr2[j] == arr3[k]:
                result.append(arr1[i])
                i += 1
                j += 1
                k += 1
            else:
                smallest = min(arr1[i], arr2[j], arr3[k])
                if arr1[i] == smallest:
                    i += 1
                if arr2[j] == smallest:
                    j += 1
                if arr3[k] == smallest:
                    k += 1
        return result

# Approach 2:
        # res = []
        # for num in arr1:
        #     if (num in arr2) and (num in arr3):
        #         res.append(num)
        # return res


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