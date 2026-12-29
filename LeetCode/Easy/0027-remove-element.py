class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        i=0
        pos=len(nums)-1
        while i<=pos:
            if nums[i]!=val:
                i+=1
            elif nums[pos]==val:
                pos-=1
            else:
                nums[i],nums[pos]=nums[pos],nums[i]
                pos-=1
                i+=1
        return i

                 
