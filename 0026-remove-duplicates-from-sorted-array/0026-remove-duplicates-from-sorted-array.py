class Solution(object):
    def removeDuplicates(self, nums):
      off = 0
      unique = 1
      cm = 1
      n = len(nums)
      
      while cm < n:
        if nums[cm] == nums[cm - 1]:
            cm += 1
            continue

        nums[off + 1] = nums[cm]
        off += 1
        unique += 1
        cm += 1
        
      return unique