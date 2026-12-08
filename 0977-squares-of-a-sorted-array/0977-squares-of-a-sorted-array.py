class Solution(object):
    def sortedSquares(self, nums):
        neg = []
        pos = []

        for num in nums:
            if num < 0:
                neg.append(num * num)
            else:
                pos.append(num * num)
        neg.reverse()

        i = 0
        j = 0
        index = 0
        res = [0] * len(nums)

        while i < len(neg) and j < len(pos):
            if neg[i] < pos[j]:
                res[index] = neg[i]
                i += 1
                index += 1
            else:
                res[index] = pos[j]
                j += 1
                index += 1
        
        while i < len(neg):
            res[index] = neg[i]
            i += 1
            index += 1
        while j < len(pos):
            res[index] = pos[j]
            j += 1
            index += 1

        return res

        