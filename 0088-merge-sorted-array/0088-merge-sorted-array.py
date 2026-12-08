class Solution(object):
    def merge(self, nums1, m, nums2, n):
        i = 0
        j = 0
        index = 0
        res = [0] * (m + n)

        while i < m and j < n:
            if nums1[i] < nums2[j]:
                res[index] = nums1[i]
                index += 1
                i += 1
            else:
                res[index] = nums2[j]
                index += 1
                j += 1

        while i < m:
            res[index] = nums1[i]
            index += 1
            i += 1
        while j < n:
            res[index] = nums2[j]
            index += 1
            j += 1
        
        nums1[:] = res