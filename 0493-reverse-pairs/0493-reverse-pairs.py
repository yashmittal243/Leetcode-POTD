class Solution:
    def reversePairs(self, nums):
        def mergeSort(arr):
            if len(arr) <= 1:
                return 0

            mid = len(arr) // 2

            left = arr[:mid]
            right = arr[mid:]

            count = mergeSort(left)
            count += mergeSort(right)

            i = 0
            j = 0

            while i < len(left) and j < len(right):
                if left[i] > 2 * right[j]:
                    count += len(left) - i
                    j += 1
                else:
                    i += 1

            arr.sort()
            return count

        return mergeSort(nums)