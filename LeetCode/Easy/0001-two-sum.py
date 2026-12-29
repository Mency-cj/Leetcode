class Solution(object):
    def twoSum(self, nums, target):
        
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        res={}
        for i in range(len(nums)):
            need=target-nums[i]
            if need in res:
                return res[need],i
            else:
                res[nums[i]]=i